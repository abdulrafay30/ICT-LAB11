# storage_estimator.py - storage and transfer estimator
file_size_mb = float(input("Enter file size in MB: "))
number_of_files = int(input("Enter number of files: "))
speed_mbps = float(input("Enter transfer speed in Mbps: "))

total_mb = file_size_mb * number_of_files
seconds = (total_mb * 8) / speed_mbps

print("Total storage:", total_mb, "MB")
print("Estimated transfer time:", seconds, "seconds")
