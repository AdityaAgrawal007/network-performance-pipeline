import re


def analyser(source_file, dest_file):
    rtt_list = []
    with open(source_file, "r") as src_file:
        for line in src_file:
            extracted_list = re.findall(
                r"(\d+\.\d+),([\d\.]+),(\d+\.?\d*),(true|false)", line
            )
            if extracted_list:
                rtt_list.append(float(extracted_list[0][2]))
    rtt_list.sort()
    list_size = len(rtt_list)
    p50 = rtt_list[int((0.5) * (list_size - 1))]
    p95 = rtt_list[int((0.95) * (list_size - 1))]
    p99 = rtt_list[int((0.99) * (list_size - 1))]

    normal = p50
    acceptable_spike = p95
    severe_spike = p99

    with open(source_file, "r") as src, open(dest_file, "w") as dst:
        dst.write("timestamp,destination,rtt_ms,success,latency_state\n")

        for line in src:
            m = re.findall(r"(\d+\.\d+),([\d\.]+),(\d+\.?\d*),(true|false)", line)
            if not m:
                continue

            ts, dest, rtt, success = m[0]
            rtt = float(rtt)

            if success == "false":
                state = "loss"
            elif rtt <= p50:
                state = "normal"
            elif rtt <= p95:
                state = "elevated"
            elif rtt <= p99:
                state = "high"
            else:
                state = "severe"

            dst.write(f"{ts},{dest},{rtt},{success},{state}\n")

    return rtt_list[0], rtt_list[-1], p50, p95, p99
