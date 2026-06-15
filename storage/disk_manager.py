import math

def caculate_disk_blocks(size_byte, block_size = 4096):
    return math.ceil(size_byte/block_size)
