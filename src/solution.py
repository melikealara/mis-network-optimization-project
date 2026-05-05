import networkx as nx
import pandas as pd
import os

def run_max_flow_analysis():
    """
    Executes the Maximum Flow analysis for the Tier-III Data Center topology.
    Reads data from a CSV file and outputs the result to a text file.
    """
    
    # 1. Define relative paths using os.path.join for cross-platform compatibility
    # Assuming the script is run from the root directory (Marmara_MIS_Project)
    data_path = os.path.join("data", "network.csv")
    output_path = os.path.join("results", "solution_output.txt")

    # 2. Load the network topology data
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not locate the dataset at {data_path}. Please check your directory structure.")
        return

    # 3. Initialize the Directed Graph
    G = nx.DiGraph()
    
    # Populate the graph with nodes and capacities from the dataframe
    for _, row in df.iterrows():
        G.add_edge(row['source'], row['target'], capacity=row['capacity'])

    # 4. Define the start (Source) and end (Sink) points of our network
    source_node = 'PDC_Core'      # Primary Data Center
    sink_node = 'DRC_Storage'     # Disaster Recovery Center

    # 5. Calculate the Maximum Flow using the networkx library
    flow_value, _ = nx.maximum_flow(G, source_node, sink_node)

    # 6. Export the strategic results to the output file
    # Using 'w' mode to overwrite previous results
    with open(output_path, 'w') as f:
        f.write("=== Strategic Cloud Infrastructure Analysis ===\n")
        f.write("Topology: Tier-III Spine-Leaf Architecture\n")
        f.write("---------------------------------------------\n")
        f.write(f"Source Node (Active): {source_node}\n")
        f.write(f"Target Node (Backup): {sink_node}\n")
        f.write(f"Calculated Maximum Throughput: {flow_value} Mbps\n")
        f.write("---------------------------------------------\n")
        f.write("Status: Optimization and Capacity Check Successful.\n")

    print(f"Analysis complete. Max Flow is {flow_value} Mbps. Check the '/results' folder.")

# Ensure the script only runs when executed directly, not when imported
if __name__ == "__main__":
    run_max_flow_analysis()