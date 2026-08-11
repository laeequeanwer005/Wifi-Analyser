import speedtest

def run_speed_test():
    try:
        st = speedtest.Speedtest()

        # Get nearby servers
        st.get_servers()

        # Automatically choose the best nearby server
        st.get_best_server()

        download = st.download() / 1_000_000
        upload = st.upload() / 1_000_000
        ping = st.results.ping

        # Ignore impossible ping values
        if ping > 1000:
            ping = "N/A"

        return {
            "download": round(download, 2),
            "upload": round(upload, 2),
            "ping": ping
        }

    except Exception as e:
        return {
            "download": "Error",
            "upload": "Error",
            "ping": str(e)
        }
    server = st.results.server["sponsor"]