def jitter_analyser(source_file, destination_file):
    with open(source_file, "r") as src_file, open(destination_file, "w") as dst_file:
        dst_file.write(
            "incident_id,start_ts,end_ts,duration_sec,max_rtt,worst_state,total_probes,loss_count,avg_loss_rate,max_loss_rate,avg_jitter_ms,max_jitter_ms\n"
        )

        next(src_file)

        for line in src_file:
            line = line.strip()
            if not line:
                continue

            parts = line.split(",")
            incident_id = parts[0]
            start_ts = float(parts[1])
            end_ts = float(parts[2])
            duration_sec = parts[3]
            max_rtt = parts[4]
            worst_state = parts[5]
            total_probes = parts[6]
            loss_count = parts[7]
            avg_loss_rate = parts[8]
            max_loss_rate = parts[9]

            # TODO: You need to provide RTT data for this incident
            # For now, assuming you have a function to get RTTs for this time range
            # rtts = get_rtts_for_incident(incident_id, start_ts, end_ts)

            # Placeholder: If you don't have RTT data yet
            rtts = []  # Replace with actual RTT collection

            # Calculate jitter
            if len(rtts) < 2:
                avg_jitter_ms = 0.0
                max_jitter_ms = 0.0
            else:
                jitters = []
                for i in range(1, len(rtts)):
                    jitter = abs(rtts[i] - rtts[i - 1])
                    jitters.append(jitter)

                avg_jitter_ms = sum(jitters) / len(jitters)
                max_jitter_ms = max(jitters)

            # Write to destination file
            dst_file.write(
                f"{incident_id},{start_ts},{end_ts},{duration_sec},{max_rtt},{worst_state},{total_probes},{loss_count},{avg_loss_rate},{max_loss_rate},{avg_jitter_ms:.4f},{max_jitter_ms:.4f}\n"
            )


# Example usage
# jitter_analyser("incidents.csv", "incidents_with_jitter.csv")
