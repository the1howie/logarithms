import sys
import math
from pprint import pprint
from time import perf_counter

# maybe it should be the LSD DP

# the gap has to be 1 or more.
# carefull, with every increment,
# the computations grow 10 fold

# set the gap
# (safest to start with 1 / about 23 mins for gap = 5)
try:
    gap = int(input("Set the gap as integer greater than or equal to 1: "))
except ValueError as e:
    raise ValueError(e)

# positive input validation
if gap < 1:
    raise ValueError("The gap has to be 1 or more.")

# set the base in the form 1.0...01
base = 1 + math.pow(10, -1 * gap)

# it takes approximately 0.006 seconds for one computation
est_time = round(math.log(10.0, base) * 0.00625 / 60, 3)
print(f"Estimated time: {est_time} minutes")

# time check
if gap >= 5:
    choice = input("\nAre you sure? (Y/n) ").strip().lower()
    if choice == "" or choice[0] != "y":
        sys.exit("Program terminated.")


# start timer
start = perf_counter()
print(f"base = {base}")
print("\nantilogarithm, \t\tlogarithm")

log_table = []
buffer = []

logarithm = 0
antilogarithm = 1.0
print(f"{antilogarithm:0<16}, \t{logarithm}")
buffer.append((antilogarithm, logarithm))

while antilogarithm * base <= 10:
    logarithm += 1
    antilogarithm *= base
    print(f"{antilogarithm:0<16}, \t{logarithm}")
    buffer.append((antilogarithm, logarithm))
    # flush buffer every chunk of 10k tuples
    if len(buffer) == 10_000:
        log_table.extend(buffer)
        buffer.clear()

if buffer:
    log_table.extend(buffer)
    buffer.clear()

# log_table[-1][0]
if antilogarithm != 10.0:
    antilog10 = 10.0
    next_antilog = log_table[-1][0] * base
    ## too slow for big arrays
    ## logarithm = log_table[-1][1] + (10.0 - log_table[-1][0]) / (next_antilog - log_table[-1][0])
    logarithm += (antilog10 - antilogarithm) / (next_antilog - antilogarithm)
    print(f"{antilogarithm:0<16}, \t{logarithm}")
    log_table.extend([(antilog10, logarithm)])

print(f"\nThe actual logarithm of 10 in base {base} = {math.log(10.0, base)}")
print()
pprint(log_table[:10])
print("...")
pprint(log_table[-10:])
end = perf_counter()
print(f"\nElapsed time {end - start} seconds.")
print(f"Estimated time: {est_time * 60} minutes")


##--------------------
##Generated Log Tables
##--------------------

##gap = 5
##antilogarithm, logarithm


##gap = 4
##antilogarithm, logarithm
##[(1.0, 0),
## (1.0001, 1),
## (1.00020001, 2),
## (1.0003000300009999, 3),
## (1.000400060004, 4),
## (1.0005001000100002, 5),
## (1.0006001500200012, 6),
## (1.0007002100350033, 7),
##...
## (9.993999897569582, 23021),
## (9.994999297559339, 23022),
## (9.995998797489095, 23023),
## (9.996998397368845, 23024),
## (9.997998097208582, 23025),
## (9.998997897018302, 23026),
## (9.999997796808005, 23027),
## (10.0, 23027.002203192482)]
##10.0000000000000, 	23027.002203192482
##The actual logarithm of 10 in base 1.0001 = 23027.002203302243
##Elapsed time 143.34932780000008 seconds.


##gap = 3
##10.0000000000000, 	2303.736096689215
##The actual logarithm of 10 in base 1.001 = 2303.7361937545857

##antilogarithm, logarithm
##[(1.0, 0),
## (1.001, 1),
## (1.0020009999999997, 2),
## (1.0030030009999995, 3),
## (1.0040060040009995, 4),
## (1.0050100100050003, 5),
## (1.0060150200150053, 6),
## (1.0070210350350202, 7),
##...
## (9.932897868022527, 2297),
## (9.942830765890548, 2298),
## (9.952773596656437, 2299),
## (9.962726370253092, 2300),
## (9.972689096623345, 2301),
## (9.982661785719968, 2302),
## (9.992644447505686, 2303),
## (10.0, 2303.736096689215)]
##Elapsed time 15.249765100000332 seconds.


##gap = 2
##10.0000000000000, 	231.40669134509363
##The actual logarithm of 10 in base 1.01 = 231.40789255876095

##antilogarithm, logarithm
##[(1.0, 0),
## (1.01, 1),
## (1.0201, 2),
## (1.030301, 3),
## (1.04060401, 4),
## (1.0510100501, 5),
## (1.061520150601, 6),
## (1.0721353521070098, 7),
##...
## (9.382295369303987, 225),
## (9.476118322997028, 226),
## (9.570879506226998, 227),
## (9.666588301289268, 228),
## (9.763254184302161, 229),
## (9.860886726145182, 230),
## (9.959495593406634, 231),
## (10.0, 231.40669134509363)]
##Elapsed time 1.8120275999999649 seconds.


##gap = 1
##antilogarithm, 	logarithm
##1.00000000000000, 	0
##1.10000000000000, 	1
##1.2100000000000002, 	2
##1.3310000000000004, 	3
##1.4641000000000006, 	4
##1.6105100000000008, 	5
##1.771561000000001, 	6
##1.9487171000000014, 	7
##2.1435888100000016, 	8
##2.357947691000002, 	9
##2.5937424601000023, 	10
##2.853116706110003, 	11
##3.1384283767210035, 	12
##3.4522712143931042, 	13
##3.797498335832415, 	14
##4.177248169415656, 	15
##4.594972986357222, 	16
##5.054470284992944, 	17
##5.559917313492239, 	18
##6.115909044841463, 	19
##6.72749994932561, 	20
##7.400249944258172, 	21
##8.140274938683989, 	22
##8.954302432552389, 	23
##9.849732675807628, 	24
##9.849732675807628, 	24.152559799477046
##The actual logarithm of 10 in base 1.1 = 24.15885792809679
##Elapsed time 0.37404609999975946 seconds.
