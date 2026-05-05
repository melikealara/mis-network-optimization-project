# Strategic Cloud Infrastructure Analysis: Tier-III ERP Migration

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![NetworkX](https://img.shields.io/badge/Library-NetworkX-green.svg)
![Status](https://img.shields.io/badge/Status-Optimization_Complete-success.svg)

## 1. Real-World Problem Context
In today's fast-paced enterprise environment, high availability and data integrity are non-negotiable. A major corporation is currently transitioning its legacy Enterprise Resource Planning (ERP) system to a modern, **Tier-III Cloud Data Center**. A Tier-III facility guarantees 99.982% uptime and requires "N+1" concurrent maintainability, meaning any component can be taken offline for maintenance without impacting operations (Uptime Institute, 2021). 

Furthermore, to ensure robust Business Continuity Planning (BCP) and meet strict Service Level Agreements (SLAs) regarding maximum allowable data loss (RPO), the data center must maintain constant, high-speed data synchronization between the Primary Data Center (PDC) and the Disaster Recovery Center (DRC) (NIST, 2010).

## 2. Problem Definition
The primary challenge is to evaluate the network's capacity to handle massive volumes of ERP database replication and disaster recovery backups dynamically. We need to determine the **absolute maximum data transfer rate (throughput)** from the source (PDC) to the sink (DRC). Identifying potential capacity bottlenecks *before* deployment is critical to prevent costly system downtimes, avoid packet drops during peak hours, and ensure seamless operational flow.

## 3. Network Model
To meet Tier-III standards, the infrastructure is designed using a **Cisco Spine-Leaf Architecture** (Cisco Systems, 2022). 
* **Spine Layer:** Acts as the high-speed backbone.
* **Leaf Layer:** Connects servers, load balancers, and external storage to the network.
* This model guarantees predictability, low latency, and prevents network loops, allowing traffic to reach any destination with a minimal number of hops.

## 4. Nodes and Edges

**Data Assumptions & Units:**
* **Capacity Unit:** All edge capacities are measured in **Mbps (Megabits per second)**. *(Note: While modern Cisco Data Centers operate at 40/100 Gbps, the dataset values have been proportionately scaled down to Mbps for the purpose of this educational simulation).*
* **Flow Assumption:** The network assumes a continuous, stable flow of data without packet loss.
* **Cost/Distance:** As this is an intra-datacenter cloud infrastructure (physically contained within the data center facilities), physical distance and transit costs are negligible. The sole constraint is bandwidth capacity.

**Nodes Matrix:**
| Node Name | Type | Description |
| :--- | :--- | :--- |
| `PDC_Core` | Source | Primary Data Center Core Router (Origin) |
| `Spine_1`, `Spine_2` | Relay / Hub | High-speed backbone switches |
| `Leaf_1` to `Leaf_4` | Access | Server access switches with peer links |
| `LB_1`, `LB_2` | Bottleneck | Load Balancers directing traffic |
| `DRC_Storage` | Sink | Disaster Recovery Center Storage (Destination) |

**Edges (Network Links):**
In this model, edges represent the physical **fiber optic connections** routing data between the network devices. 

**Edges Capacity Matrix (`network.csv`):**
The dataset defining the infrastructure consists of the following localized connections:

| Source Node | Target Node | Link Capacity |
| :--- | :--- | :--- |
| `PDC_Core` | `Spine_1` | 800 Mbps |
| `PDC_Core` | `Spine_2` | 800 Mbps |
| `Spine_1` | `Leaf_1` | 400 Mbps |
| `Spine_1` | `Leaf_2` | 400 Mbps |
| `Spine_2` | `Leaf_3` | 400 Mbps |
| `Spine_2` | `Leaf_4` | 400 Mbps |
| `Leaf_1` | `LB_1` | 250 Mbps |
| `Leaf_2` | `LB_1` | 250 Mbps |
| `Leaf_3` | `LB_2` | 250 Mbps |
| `Leaf_4` | `LB_2` | 250 Mbps |
| `LB_1` | `DRC_Storage` | 300 Mbps |
| `LB_2` | `DRC_Storage` | 300 Mbps |
| `Leaf_1` | `Leaf_2` | 150 Mbps |
| `Leaf_3` | `Leaf_4` | 150 Mbps |

**Dataset Structure (`network.csv`):**
These physical edges are mathematically represented in the dataset using 3 columns:
1. `source`: The starting node of the fiber link.
2. `target`: The receiving node of the fiber link.
3. `capacity`: The maximum bandwidth (in Mbps) that the specific link can handle.

## 5. Selected Algorithm
The analysis utilizes the **Max-Flow Min-Cut Theorem** (Ford & Fulkerson, 1956). This fundamental concept in optimization theory states that the maximum amount of flow passing from the source to the sink is equal to the total weight of the edges in a minimum cut. 

Mathematically, it is expressed as:

$$ \max f(S, T) = \min c(S, T) $$

Where $f(S, T)$ represents the total data flow from the Primary Data Center (Source) to the Disaster Recovery Center (Sink), and $c(S, T)$ represents the capacity of the network's bottleneck (the Minimum Cut).

The model is computationally solved using the Python `networkx` library, ensuring that data transmission adheres strictly to the physical capacity constraints of the fiber optic edges.

## 6. Python Implementation
The mathematical model is implemented using Python's `networkx` library for graph theory and optimization, and `pandas` for data ingestion. 
* **`src/solution.py`:** Serves as the core analytical engine, executing the algorithm automatically and generating raw quantitative outputs.
* **`notebooks/analysis.ipynb`:** Serves as the interactive visualization tool (using `matplotlib`) for executive reporting and sensitivity analysis.

## 7. Results
* **Calculated Maximum Throughput:** **600 Mbps**
* Despite the Spine layer having a total bandwidth capacity of **800 Mbps** (400 Mbps per Spine), the actual data reaching the DRC is capped at 600 Mbps. 
* The system is fully operational but exhibits a severe capacity saturation at the final network layer.

**Visual Flow Analysis:**

![Tier-III Network Flow Visualization](results/network_visualization.png)

> *The visualization above illustrates the active data routing. The thick orange paths represent the **Critical Path** carrying the active flow. The dashed gray lines represent the redundant (passive) links available for failover scenarios (e.g., if the primary link to `LB_1` drops, the system dynamically reroutes traffic via the passive links to `LB_2`). As explicitly visible, the traffic perfectly bottlenecks at the Load Balancer (`LB_1` and `LB_2`) junctions before reaching the DRC Storage.* 

## 8. Managerial Implementation
This analytical output provides critical insights for strategic IT investment and risk management:

* **1. Targeted CapEx Allocation (ROI Optimization):** The analysis proves that investing in wider Spine cables or upgrading Leaf switches will yield **0% ROI** regarding throughput. The "Min-Cut" constraint is strictly at the Load Balancer layer (`LB_1` and `LB_2` outputs at 300 Mbps each). Budget should be exclusively directed to upgrading LB capacities to increase overall ERP database replication and module synchronization speeds.
* **2. Business Continuity & Risk (Single Point of Failure):** Through sensitivity analysis (N-1 failure simulation), it is observed that if `LB_1` fails, system capacity drops instantly by 50%. While Tier-III provides hardware redundancy, relying on these specific bottlenecks poses an operational risk to ERP RTO (Recovery Time Objective) and violates strict concurrent maintainability principles (Uptime Institute, 2021). 
* **3. Scalability Strategy:** By isolating the bottleneck, the management can safely onboard new ERP modules (such as heavy analytical dashboards) knowing the exact limits of the current infrastructure, preventing unplanned network congestion.

## 9. How to Run the Code
Ensure you have the required libraries installed (`pip install -r requirements.txt`).

**To run the core analysis engine:**
```bash
# Navigate to the project root directory
python src/solution.py
# Check the /results folder for the text output.
```


**To view visual analysis and charts:**
* Open Visual Studio Code.
* Navigate to notebooks/analysis.ipynb.
* Select your Python Kernel and run the cells sequentially to generate the graph.


## 10. References
* Ford, L. R., & Fulkerson, D. R. (1956). Maximal Flow through a Network. Canadian Journal of Mathematics, 8(3), 399-404.
* Cisco Systems, Inc. (2022). Cisco Data Center Spine-and-Leaf Architecture: Design Overview.
* Uptime Institute. (2021). Data Center Site Infrastructure Tier Standard: Topology.
* Hagberg, A. A., et al. (2008). Exploring Network Structure, Dynamics, and Function using NetworkX.
* NIST. (2010). Contingency Planning Guide for Federal Information Systems (NIST SP 800-34 Rev. 1).

