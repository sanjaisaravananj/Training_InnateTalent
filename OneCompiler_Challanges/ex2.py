import struct

n = float(input())
n = struct.unpack('f', struct.pack('f', n))[0]

print("%.5f" % n)
print("%.4f" % n)
print("%.3f" % n)
print("%.2f" % n)
print("%.1f" % n)
print("%.0f" % n)