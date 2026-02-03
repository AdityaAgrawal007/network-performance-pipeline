import re


def ping_parser(raw_data_target):

    destination_file = f"data/latancy/ping.csv"
    source_file = f"raw_data/ping/{raw_data_target}.log"

    with open(source_file, "r") as src_file:
        with open(destination_file, "a") as dest_file:
            dest_file.write("timestamp,destination,rtt_ms,success\n")

            for line in src_file:
                failed_list = re.findall(r"Request timeout for icmp_seq=\d+", line)
                if failed_list:
                    dest_file.write(f",{raw_data_target},,false\n")
                    continue

                extracted_list = re.findall(
                    r"\[(\d+\.\d+)\].*from\s+([\d\.]+).*time=(\d+\.?\d*)\s*ms", line
                )
                if extracted_list:
                    for word in extracted_list:
                        dest_file.write(f"{word[0]},{word[1]},{word[2]},true\n")
