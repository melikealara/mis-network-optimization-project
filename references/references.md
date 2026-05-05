# 📚 Comprehensive Bibliography & Technical References

The methodology, architectural choices, and algorithms applied in this project are grounded in the following technical and academic standards:

### 1. Theoretical Foundation & Optimization
* **Ford, L. R., & Fulkerson, D. R. (1956).** *Maximal Flow through a Network.* Canadian Journal of Mathematics, 8(3), 399-404. 
  * **DOI:** [10.4153/CJM-1956-045-5](https://doi.org/10.4153/CJM-1956-045-5)
  * **Application in Project:** This foundational paper provides the mathematical proof for the algorithm used to identify the capacity bottleneck at the Load Balancer layer (Min-Cut).

### 2. Software & Python Libraries
* **Hagberg, A. A., Schult, D. A., & Swart, P. J. (2008).** *Exploring Network Structure, Dynamics, and Function using NetworkX.* Proceedings of the 7th Python in Science Conference (SciPy2008), Pasadena, CA USA, 11-15.
  * **Link:** [SciPy Proceedings - NetworkX](https://doi.org/10.25080/TCWV9851)
  * **Application in Project:** The primary Python library utilized in `solution.py` to construct the directed graph (DiGraph) and programmatically execute the `nx.maximum_flow` calculations.

### 3. Infrastructure & Business Continuity Standards
* **Cisco Systems, Inc.** *Cisco Massively Scalable Data Center Network Fabric Design and Operation White Paper* (White Paper C11-743245).
  * **Link:** [Cisco Official Documentation](https://www.cisco.com/c/en/us/products/collateral/switches/nexus-9000-series-switches/white-paper-c11-743245.html)
  * **Application in Project:** Guided the structural design of the 10-node network DiGraph, justifying the removal of the Spanning Tree Protocol (STP) in favor of fully active, redundant fiber paths.
* **Uptime Institute. (2021).** *Tier Classification System* 
  * **Link:** [Uptime Institute Tier Standards](https://uptimeinstitute.com/tiers)
  * **Application in Project:** Used to justify the N+1 redundancy logic, concurrent maintainability requirements, and the specific failure scenarios tested in the sensitivity analysis for ERP continuity.
* **NIST. (2010).** *Contingency Planning Guide for Federal Information Systems.* (NIST Special Publication 800-34 Rev. 1).
  * **Link:** [NIST Official Documentation](https://csrc.nist.gov/publications/detail/sp/800-34/rev-1/final)
  * **Application in Project:** Provided the foundational context for Business Continuity Planning (BCP), Disaster Recovery routing, and the necessity of high-throughput data synchronization.
