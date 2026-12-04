"""Conservative pre-launch RAM/VRAM estimates for GGUF models."""

import ctypes
import os
import re
import shutil
import subprocess
import struct
import threading
from pathlib import Path

GIB = 1024 ** 3
_cache = {}
_cache_lock = threading.Lock()


def _read_string(fh):
    size, = struct.unpack('<Q', fh.read(8))
    return fh.read(size).decode('utf-8', 'replace')


def _skip_value(fh, kind):
    sizes = {0: 1, 1: 1, 2: 2, 3: 2, 4: 4, 5: 4, 6: 4, 7: 1, 10: 8, 11: 8, 12: 8}
    if kind == 8:
        size, = struct.unpack('<Q', fh.read(8)); fh.seek(size, 1)
    elif kind == 9:
        element, count = struct.unpack('<IQ', fh.read(12))
        if element == 8:
            for _ in range(count):
                size, = struct.unpack('<Q', fh.read(8)); fh.seek(size, 1)
        elif element in sizes:
            fh.seek(sizes[element] * count, 1)
        else:
            raise ValueError('Unsupported GGUF metadata array')
    elif kind in sizes:
        fh.seek(sizes[kind], 1)
    else:
        raise ValueError(f'Unsupported GGUF metadata type {kind}')


def inspect_gguf(path):
    """Read a GGUF header (never tensor contents) and cache by file size/mtime."""
    path = Path(path).resolve()
    stat = path.stat()
    key = (os.path.normcase(str(path)), stat.st_size, stat.st_mtime_ns)
    with _cache_lock:
        if key in _cache:
            return dict(_cache[key])
    with path.open('rb') as fh:
        if fh.read(4) != b'GGUF':
            raise ValueError('Файл не является GGUF')
        version, tensor_count, metadata_count = struct.unpack('<IQQ', fh.read(20))
        if version not in (2, 3):
            raise ValueError(f'Неподдерживаемая версия GGUF: {version}')
        meta = {}
        for _ in range(metadata_count):
            name = _read_string(fh)
            kind, = struct.unpack('<I', fh.read(4))
            if name == 'split.count':
                if kind in (4, 10):
                    meta[name], = struct.unpack('<I' if kind == 4 else '<Q', fh.read(4 if kind == 4 else 8))
                else:
                    _skip_value(fh, kind)
            elif name in ('general.architecture',) or name.endswith(('.block_count', '.embedding_length', '.head_count', '.head_count_kv', '.context_length', '.attention.head_count_kv', '.attention.key_length', '.attention.value_length')):
                if kind in (4, 5):
                    value, = struct.unpack('<I' if kind == 4 else '<i', fh.read(4))
                    meta[name] = value
                elif kind in (10, 11):
                    value, = struct.unpack('<Q' if kind == 10 else '<q', fh.read(8))
                    meta[name] = value
                elif kind == 8:
                    meta[name] = _read_string(fh)
                else:
                    _skip_value(fh, kind)
            else:
                _skip_value(fh, kind)
        for _ in range(tensor_count):
            _read_string(fh)
            dims, = struct.unpack('<I', fh.read(4))
            fh.seek(8 * dims + 12, 1)
        alignment = meta.get('general.alignment', 32)
        data_start = (fh.tell() + alignment - 1) // alignment * alignment
    weight_bytes = max(0, stat.st_size - data_start)
    split_count = meta.get('split.count', 1)
    if isinstance(split_count, int) and split_count > 1:
        match = re.match(r'^(.*?)-\d{5}-of-\d{5}(\.gguf)$', path.name, re.I)
        if match:
            total = 0
            for shard in path.parent.glob(f"{match.group(1)}-*-of-{split_count:05d}{match.group(2)}"):
                try:
                    total += shard.stat().st_size
                except OSError:
                    pass
            if total:
                weight_bytes = total
    facts = {'version': version, 'metadata': meta, 'weight_bytes': weight_bytes, 'file_bytes': stat.st_size}
    with _cache_lock:
        _cache[key] = facts
    return dict(facts)


class _MemoryStatusEx(ctypes.Structure):
    _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong),
                ('ullTotalPhys', ctypes.c_ulonglong), ('ullAvailPhys', ctypes.c_ulonglong),
                ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong),
                ('ullTotalVirtual', ctypes.c_ulonglong), ('ullAvailVirtual', ctypes.c_ulonglong),
                ('ullAvailExtendedVirtual', ctypes.c_ulonglong)]


def available_ram():
    if os.name == 'nt':
        status = _MemoryStatusEx(); status.dwLength = ctypes.sizeof(status)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
            return int(status.ullAvailPhys), int(status.ullTotalPhys)
    try:
        pages = os.sysconf('SC_AVPHYS_PAGES'); page_size = os.sysconf('SC_PAGE_SIZE')
        total_pages = os.sysconf('SC_PHYS_PAGES')
        return pages * page_size, total_pages * page_size
    except (ValueError, OSError, AttributeError):
        return None, None


def nvidia_memory():
    command = shutil.which('nvidia-smi')
    if not command:
        return []
    try:
        result = subprocess.run([command, '--query-gpu=name,memory.free,memory.total', '--format=csv,noheader,nounits'],
                                capture_output=True, text=True, timeout=3,
                                creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        devices = []
        if result.returncode == 0:
            for line in result.stdout.splitlines():
                parts = [p.strip() for p in line.split(',')]
                if len(parts) == 3:
                    devices.append({'name': parts[0], 'free': int(parts[1]) * 1024**2, 'total': int(parts[2]) * 1024**2})
        return devices
    except (OSError, ValueError, subprocess.SubprocessError):
        return []


def dxgi_memory():
    """Query per-adapter local-memory budget using DXGI (AMD, NVIDIA, Intel)."""
    if os.name != 'nt':
        return []

    class LUID(ctypes.Structure):
        _fields_ = [('LowPart', ctypes.c_ulong), ('HighPart', ctypes.c_long)]

    class AdapterDesc1(ctypes.Structure):
        _fields_ = [('Description', ctypes.c_wchar * 128), ('VendorId', ctypes.c_uint),
                    ('DeviceId', ctypes.c_uint), ('SubSysId', ctypes.c_uint), ('Revision', ctypes.c_uint),
                    ('DedicatedVideoMemory', ctypes.c_size_t), ('DedicatedSystemMemory', ctypes.c_size_t),
                    ('SharedSystemMemory', ctypes.c_size_t), ('AdapterLuid', LUID), ('Flags', ctypes.c_uint)]

    class VideoMemoryInfo(ctypes.Structure):
        _fields_ = [('Budget', ctypes.c_ulonglong), ('CurrentUsage', ctypes.c_ulonglong),
                    ('AvailableForReservation', ctypes.c_ulonglong), ('CurrentReservation', ctypes.c_ulonglong)]

    def method(ptr, index, restype, *argtypes):
        vtable = ctypes.cast(ptr, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
        return ctypes.WINFUNCTYPE(restype, ctypes.c_void_p, *argtypes)(vtable[index])

    dxgi = ctypes.WinDLL('dxgi')
    factory = ctypes.c_void_p()
    create = dxgi.CreateDXGIFactory1
    create.argtypes = [ctypes.POINTER(ctypes.c_byte), ctypes.POINTER(ctypes.c_void_p)]
    create.restype = ctypes.c_long
    factory_iid = (ctypes.c_byte * 16).from_buffer_copy(bytes.fromhex('78ae0a776ff2ba4da829253c83d1b387'))
    if create(factory_iid, ctypes.byref(factory)) < 0:
        return []
    adapter3_iid = (ctypes.c_byte * 16).from_buffer_copy(bytes.fromhex('a467596492131043a7988053ce3e93fd'))
    result = []
    try:
        enum = method(factory, 12, ctypes.c_long, ctypes.c_uint, ctypes.POINTER(ctypes.c_void_p))
        for index in range(32):
            adapter = ctypes.c_void_p()
            if enum(factory, index, ctypes.byref(adapter)) < 0:
                break
            try:
                desc = AdapterDesc1()
                get_desc = method(adapter, 10, ctypes.c_long, ctypes.POINTER(AdapterDesc1))
                if get_desc(adapter, ctypes.byref(desc)) < 0:
                    continue
                adapter3 = ctypes.c_void_p()
                query = method(adapter, 0, ctypes.c_long, ctypes.POINTER(ctypes.c_byte), ctypes.POINTER(ctypes.c_void_p))
                if query(adapter, adapter3_iid, ctypes.byref(adapter3)) < 0:
                    result.append({'name': desc.Description, 'free': None, 'total': int(desc.DedicatedVideoMemory)})
                    continue
                try:
                    info = VideoMemoryInfo()
                    query_info = method(adapter3, 14, ctypes.c_long, ctypes.c_uint, ctypes.c_uint, ctypes.POINTER(VideoMemoryInfo))
                    hr = query_info(adapter3, 0, 0, ctypes.byref(info))
                    if hr >= 0:
                        result.append({'name': desc.Description,
                                       'free': max(0, int(info.Budget-info.CurrentUsage)),
                                       'total': int(desc.DedicatedVideoMemory),
                                       'budget': int(info.Budget), 'usage': int(info.CurrentUsage)})
                    else:
                        result.append({'name': desc.Description, 'free': None, 'total': int(desc.DedicatedVideoMemory)})
                finally:
                    method(adapter3, 2, ctypes.c_ulong)(adapter3)
            finally:
                method(adapter, 2, ctypes.c_ulong)(adapter)
    finally:
        method(factory, 2, ctypes.c_ulong)(factory)
    return result


def gpu_devices():
    nvidia = nvidia_memory()
    dxgi = dxgi_memory()
    devices = []
    for item in dxgi:
        match = next((known for known in nvidia if item['name'].casefold() in known['name'].casefold() or
                      known['name'].casefold() in item['name'].casefold()), None)
        devices.append({**item, **match} if match else item)
    for item in nvidia:
        if not any(item['name'].casefold() in known['name'].casefold() or
                   known['name'].casefold() in item['name'].casefold() for known in devices):
            devices.append(item)
    return devices


def estimate(model_path, params):
    facts = inspect_gguf(model_path)
    meta = facts['metadata']
    arch = meta.get('general.architecture', '')
    layers = int(meta.get(f'{arch}.block_count', 0) or 0)
    heads = int(meta.get(f'{arch}.attention.head_count', 0) or 0)
    kv_heads = int(meta.get(f'{arch}.attention.head_count_kv', 0) or heads or 0)
    embedding = int(meta.get(f'{arch}.embedding_length', 0) or 0)
    key_len = int(meta.get(f'{arch}.attention.key_length', 0) or (embedding // heads if heads else 0))
    value_len = int(meta.get(f'{arch}.attention.value_length', 0) or key_len)
    ctx = max(1, int(params.get('--ctx-size', 16384) or 16384))
    parallel = max(1, int(params.get('--parallel', 1) or 1))
    cache_bytes = {'f32': 4, 'f16': 2, 'bf16': 2, 'q8_0': 1.0625, 'q8_1': 1.125,
                   'q5_0': .6875, 'q5_1': .75, 'q4_0': .5625, 'q4_1': .625, 'iq4_nl': .5625}
    cache_k = cache_bytes.get(str(params.get('--cache-type-k', 'q8_0')).lower(), 1.0625)
    cache_v = cache_bytes.get(str(params.get('--cache-type-v', 'q8_0')).lower(), 1.0625)
    kv_per_token = layers * kv_heads * (key_len * cache_k + value_len * cache_v)
    kv_total = int(kv_per_token * ctx * parallel)
    no_kv_offload = bool(params.get('--no-kv-offload', False))
    gpu_layers_raw = str(params.get('--n-gpu-layers', '99')).strip().lower()
    try:
        gpu_layers = layers if gpu_layers_raw in ('', '99', '-1', 'auto') else min(layers, max(0, int(gpu_layers_raw)))
    except ValueError:
        gpu_layers = layers
    gpu_fraction = gpu_layers / layers if layers else 1.0
    weights = facts['weight_bytes']
    vram_weights = int(weights * gpu_fraction)
    vram_kv = 0 if no_kv_offload else int(kv_total * gpu_fraction)
    # Leave room for compute buffers, CUDA/Vulkan allocations and allocator fragmentation.
    vram_estimate = int((vram_weights + vram_kv) * 1.12 + 512 * 1024**2) if gpu_fraction else 0
    ram_estimate = int((weights * (1 - gpu_fraction) + (kv_total if no_kv_offload else kv_total * (1-gpu_fraction))) * 1.08 + 512*1024**2)
    ram_free, ram_total = available_ram()
    gpus = gpu_devices()
    device = str(params.get('--device', '') or '').strip().lower()
    if device.startswith(('cuda', 'hip')):
        vendor_pattern = r'nvidia|geforce|tesla' if device.startswith('cuda') else r'radeon|amd'
        match = re.search(r'(?:cuda|hip)(\d+)', device)
        ordinal = int(match.group(1)) if match else 0
        compatible = [item for item in gpus if re.search(vendor_pattern, item['name'], re.I)]
        gpu = compatible[ordinal] if ordinal < len(compatible) else None
    elif device.startswith('vulkan') and device[6:].isdigit():
        vulkan_index = int(device[6:])
        gpu = gpus[vulkan_index] if vulkan_index < len(gpus) else None
    else:
        gpu = None
    if gpu is None:
        gpu = next((item for item in gpus if re.search(r'RX 6600|Radeon RX 6600', item['name'], re.I)), None)
    if gpu is None and gpus:
        gpu = max(gpus, key=lambda item: item.get('total', 0))
    return {'model': facts, 'gpu': gpu, 'vram_estimate': vram_estimate, 'ram_estimate': ram_estimate,
            'ram_free': ram_free, 'ram_total': ram_total, 'gpu_fraction': gpu_fraction,
            'kv_total': kv_total, 'kv_offload': not no_kv_offload}
