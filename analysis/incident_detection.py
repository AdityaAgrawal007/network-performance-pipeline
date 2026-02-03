import re


def detect_incidents(source_file, dest_file):
    incident_id = 0
    in_incident = False
    start_ts = None
    last_ts = None
    max_rtt = 0.0
    worst_state = None
    last_bad_ts = None
    all_rows = []

    with open(source_file, "r") as src, open(dest_file, "w") as dst:
        dst.write(
            "incident_id,start_ts,end_ts,duration_sec,max_rtt,worst_state,total_probes,loss_count,avg_loss_rate,max_loss_rate\n"
        )

        for line in src:
            m = re.findall(
                r"(\d+\.\d+),([\d\.]+),(\d+\.?\d*),(true|false),(\w+)",
                line,
            )
            if not m:
                continue
            ts, _, rtt, success, state = m[0]
            all_rows.append(
                {"ts": float(ts), "rtt": float(rtt), "success": success, "state": state}
            )

        for row in all_rows:
            ts = row["ts"]
            rtt = row["rtt"]
            state = row["state"]
            last_ts = ts

            if state != "normal":
                last_bad_ts = ts
                if not in_incident:
                    incident_id += 1
                    in_incident = True
                    start_ts = ts
                    max_rtt = rtt
                    worst_state = state
                else:
                    max_rtt = max(max_rtt, rtt)
                    if state == "severe":
                        worst_state = "severe"
                    elif state == "high" and worst_state != "severe":
                        worst_state = "high"
            else:
                if in_incident and start_ts is not None:
                    end_ts = last_bad_ts if last_bad_ts is not None else start_ts
                    duration = end_ts - start_ts
                    incident_rows = [
                        r for r in all_rows if start_ts <= r["ts"] <= end_ts
                    ]
                    total_probes = len(incident_rows)
                    loss_count = sum(
                        1 for r in incident_rows if r["success"] == "false"
                    )
                    avg_loss_rate = (
                        loss_count / total_probes if total_probes > 0 else 0.0
                    )
                    max_loss_rate = calculate_max_loss_rate(incident_rows)
                    dst.write(
                        f"{incident_id},{start_ts},{end_ts},{duration},{max_rtt},{worst_state},{total_probes},{loss_count},{avg_loss_rate:.4f},{max_loss_rate:.4f}\n"
                    )
                    in_incident = False
                    start_ts = None
        # if and incident is ongoing and the file ends then we handle that case as follows
        if in_incident and start_ts is not None and last_ts is not None:
            end_ts = last_bad_ts if last_bad_ts is not None else start_ts
            duration = end_ts - start_ts
            incident_rows = [r for r in all_rows if start_ts <= r["ts"] <= end_ts]
            total_probes = len(incident_rows)
            loss_count = sum(1 for r in incident_rows if r["success"] == "false")
            avg_loss_rate = loss_count / total_probes if total_probes > 0 else 0.0
            max_loss_rate = calculate_max_loss_rate(incident_rows)
            dst.write(
                f"{incident_id},{start_ts},{end_ts},{duration},{max_rtt},{worst_state},{total_probes},{loss_count},{avg_loss_rate:.4f},{max_loss_rate:.4f}\n"
            )


def calculate_max_loss_rate(incident_rows):
    if not incident_rows:
        return 0.0
    max_rate = 0.0
    window_size = 10.0
    sorted_rows = sorted(incident_rows, key=lambda x: x["ts"])
    for i, start_row in enumerate(sorted_rows):
        window_start = start_row["ts"]
        window_end = window_start + window_size
        window_probes = 0
        window_losses = 0
        for row in sorted_rows[i:]:
            if row["ts"] <= window_end:
                window_probes += 1
                if row["success"] == "false":
                    window_losses += 1
            else:
                break
        if window_probes > 0:
            window_rate = window_losses / window_probes
            max_rate = max(max_rate, window_rate)
    return max_rate
