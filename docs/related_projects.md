# Related Projects

Several open-source projects share similar goals with Juggler, such as managing multi-instance applications on Kubernetes or providing on-demand environment provisioning.

## Comparison Table

| Project | Primary Language | Target Apps | Key Features |
| :--- | :--- | :--- | :--- |
| **Juggler** | Python (Django) | Any web app | On-demand pods, OIDC/JWT forwarding, simple UI. |
| [ShinyProxy](https://www.shinyproxy.io/) | Java (Spring) | Any web app | OpenID Connect, high scalability, multiple backends (K8s, Docker). |
| [JupyterHub](https://jupyterhub.readthedocs.io/) | Python | Notebooks (mostly) | User-specific instances, KubeSpawner for Kubernetes. |
| [Octopod](https://typeable.io/octopod) | Haskell | Helm charts | Self-service portal for non-technical users, Helm-based. |
| [KubePlus](https://github.com/cloud-ark/kubeplus) | Go | Any web app | SaaS-style isolation, CRD-based instance management. |
| [U-Store](https://github.com/unifie-cloud/u-store) | TypeScript | Any web app | SaaS template for single-tenant apps on Kubernetes. |
| [OpenPitrix](https://openpitrix.io/) | Go | Any app | Multi-cloud application management, lifecycle control. |

## Detailed Comparison

### ShinyProxy
ShinyProxy is perhaps the most similar project to Juggler in terms of its "gatekeeper" role. While Juggler is built with Django, ShinyProxy uses Java and Spring. Both projects allow users to spin up their own isolated containers on demand and handle proxying and authentication (including OIDC).

### JupyterHub (KubeSpawner)
Conceptually, Juggler's "juggling" of pods is very similar to how JupyterHub uses KubeSpawner to provision notebook servers for individual users. While JupyterHub is specialized for interactive computing, the underlying mechanism for managing per-user Kubernetes resources is comparable.

### Octopod
Octopod focuses on the "Self-Service Portal" aspect, allowing non-technical team members to deploy and manage their own instances of an application using Helm charts. It is particularly useful for staging and preview environments.

### KubePlus
KubePlus provides a framework for building SaaS offerings on Kubernetes. It uses Custom Resource Definitions (CRDs) to manage application instances, providing namespace-level isolation. It is more of an infrastructure-level tool compared to Juggler's application-level management.

### U-Store
U-Store is an open-source template designed to turn single-tenant applications into multi-tenant SaaS platforms by running separate copies in Kubernetes for each customer, similar to Juggler's multi-instance approach.
