from pygrabber.dshow_graph import FilterGraph
def list_devices():
    try:
        graph = FilterGraph()
        devices = graph.get_input_devices()
        if not devices: print("No video devices found."); return
        print("Detected video devices:")
        for i, d in enumerate(devices): print(f"[{i}] {d}")
    except Exception as e: print("Error:", e)
if __name__ == "__main__": list_devices()
