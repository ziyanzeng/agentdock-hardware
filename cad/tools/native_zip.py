"""Read native ZIP entries, including Fusion's Zstandard method 93."""
import struct,zlib,ctypes,ctypes.util
Z=ctypes.CDLL(ctypes.util.find_library('zstd'))
Z.ZSTD_decompress.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_size_t];Z.ZSTD_decompress.restype=ctypes.c_size_t
Z.ZSTD_isError.argtypes=[ctypes.c_size_t];Z.ZSTD_isError.restype=ctypes.c_uint

def read_entry(archive,info):
 if info.compress_type!=93:return archive.read(info)
 with open(archive.filename,'rb') as f:
  f.seek(info.header_offset);header=f.read(30)
  assert header[:4]==b'PK\x03\x04'
  name_len,extra_len=struct.unpack_from('<HH',header,26)
  f.seek(name_len+extra_len,1);raw=f.read(info.compress_size)
 target=ctypes.create_string_buffer(max(1,info.file_size));source=ctypes.create_string_buffer(raw)
 count=Z.ZSTD_decompress(target,info.file_size,source,len(raw));assert not Z.ZSTD_isError(count)
 result=target.raw[:count];assert len(result)==info.file_size and zlib.crc32(result)==info.CRC
 return result

def verify(archive):
 for info in archive.infolist():
  if not info.is_dir():read_entry(archive,info)
 return True
