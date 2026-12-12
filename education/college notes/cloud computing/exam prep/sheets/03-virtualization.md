# W05 to W06: Virtualization

## What this covers
Virtualization is how cloud infrastructure is built: physical resources are represented in software so several isolated guests share one machine. It covers the three components of a virtualized environment, hypervisor types, the three hardware techniques, containers, and the privilege model underneath.

## Definitions you must be able to state

- **Virtualization**: representing physical computing resources in virtual form through software.
- **Emulation**: replicating a system by recreating its hardware or software environment.
- **Guest**: the component interacting with the virtualization layer rather than the host.
- **Host**: the original physical environment.
- **Virtualization layer**: recreates the environment where the guest operates.
- **Hypervisor**: the hardware virtualization layer, also called the VMM.
- **Type 1 hypervisor**: native or bare metal VMM on hardware, used in data centres and cloud. ESXi, Hyper-V, KVM.
- **Type 2 hypervisor**: hosted VMM on a host OS, used on desktops. VirtualBox, VMware Workstation, Parallel Desktop.
- **Full virtualization**: emulated hardware, an unmodified and unaware guest at ring 1, trapping on ring 0 attempts.
- **Binary translation**: the hypervisor rewrites kernel level code that cannot be virtualized. User code runs directly.
- **Paravirtualization**: a modified guest knows the hypervisor and uses hypercalls for sensitive instructions, so no emulation is needed.
- **Hypercall**: the call a modified guest kernel makes instead of a sensitive instruction.
- **Hardware assisted virtualization**: CPU extensions add root and non root modes so the guest runs privileged instructions directly. Intel VT, AMD-V.
- **Root operation mode**: the hypervisor mode with the highest privilege.
- **Non root operation mode**: guest mode allowing ring 0 without real hardware privilege.
- **OS level virtualization**: no hypervisor. One kernel creates isolated user space instances called containers. Also containerization.
- **Container**: a user space instance with its own file system view, IP, configuration and devices.
- **VM**: a virtual machine, the guest image of an OS plus applications, several per physical host.
- **Privileged instructions**: run only under restrictions, for example I/O and CPU registers.
- **Non privileged instructions**: run without interfering with other tasks, for example arithmetic.
- **Ring**: the privilege hierarchy, 0 kernel, 1 and 2 OS services, 3 applications.
- **ISA**: the instruction set architecture. User ISA serves applications, system ISA the OS.
- **ABI**: separates the OS from applications, defining system calls, data types and executable format.
- **API**: the highest abstraction level, interfacing applications to libraries or the OS.
- **Storage virtualization**: pooling storage devices so they appear as one, as with a SAN.
- **Network virtualization**: moving network resources from hardware to software through VLANs, overlays, VPNs and NFV.
- **Desktop virtualization**: a software desktop decoupled from the client. Many desktop OS instances on one hypervisor is VDI.

Three template terms are barely covered. **Snapshot** never appears in the extracted text. **Live migration** is named once, only as a feature of hardware assisted virtualization, with no mechanism given. **Consolidation** appears only as the scenario OS level virtualization suits.

## Formulas and numbers
The deck gives no formula: no consolidation ratio, no overhead expression, no worked example. Its only claim is qualitative, that interception adds guest latency. Any ratio is not recoverable from the extracted text, check slide 53.

## Comparisons and traps

### Type 1 versus type 2

| Property | Type 1, bare metal | Type 2, hosted |
|---|---|---|
| Placement | On hardware | On a host OS |
| Performance | Better, direct access | Degraded, through the host OS |
| Control | More admin control | Less |
| Hardware support | Limited drivers | Wide, host OS drivers |
| Installation | Harder | Easier |
| Examples | ESXi, Hyper-V, KVM | VirtualBox, Workstation, Parallel Desktop |

### Full versus para versus hardware assisted

| Property | Full | Paravirtualization | Hardware assisted |
|---|---|---|---|
| Guest aware | No | Yes | Yes |
| Guest OS modified | No | Yes, kernel and hypercall API | No |
| Sensitive instructions | Binary translation, trap | Hypercall | Direct execution, non root mode |
| Guest ring | Ring 1 | Ring 1 in domain U | Ring 0 in non root mode |
| Overhead | Higher | Lower, no emulation | Offloaded to CPU |
| Compatibility | Runs unmodified OS | Cannot run unmodified OS | Needs VT or AMD-V |
| Weakness | Complexity, one attack point | Portability, maintenance | Hardware dependency, VM traps |
| Example | ESXi, VMware | Xen | Intel VT, AMD-V |

### VM versus container

| Property | VM | Container |
|---|---|---|
| Unit virtualized | A whole machine | User space inside one OS |
| Layer | Hypervisor | OS kernel |
| OS per instance | Full guest OS | Shared kernel |
| Startup | Full OS boot | Kernel already running |
| Overhead | Emulation and interception | Little or none |
| Flexibility | Any OS | One OS |
| Isolation | Strong, isolated | Weak, shared kernel |
| Breach impact | Contained | May affect siblings |

### Virtualization versus consolidation

| Term | Meaning here |
|---|---|
| Virtualization | The technique creating virtual versions of physical resources |
| Consolidation | The operational goal of packing workloads onto fewer machines |
| Relationship | Virtualization enables it, not a synonym |
| Named case | OS level virtualization suits servers sharing one OS and framework |

### Traps

- OS level virtualization is process level, not hardware level, though it serves consolidation.
- Programming language level says VM but has no hypervisor. The JVM runs bytecode.
- Application level emulates partial file systems and libraries, not a machine. Wine.
- Hardware assisted virtualization is a technique, not a hypervisor type. It can sit under either.
- Paravirtualization alone changes the guest kernel. Full keeps the guest at ring 1.
- Type 2 is not worse overall, it wins on compatibility and easy setup.
- Xen is paravirtualization, VMware full virtualization, KVM both a type 1 and full virtualization example.

## Twenty likely questions

1. Virtualization represents resources in virtual form using what? Answer: software, not firmware.
2. Which is NOT a component: guest, layer, host, scheduler? Answer: scheduler.
3. A hypervisor with no host OS underneath is which type? Answer: type 1, bare metal.
4. Which is NOT type 1: ESXi, Hyper-V, KVM, VirtualBox? Answer: VirtualBox, a type 2.
5. Why is type 2 slower? Answer: requests go through the host OS.
6. Which ring does an unmodified guest run at in full virtualization? Answer: ring 1, trapping on ring 0.
7. Which technique modifies the guest kernel? Answer: paravirtualization.
8. What replaces sensitive instructions? Answer: hypercalls.
9. Which drawback is paravirtualization only? Answer: poor compatibility and portability.
10. Hardware assisted guest mode? Answer: non root, ring 0 without real privilege.
11. Intel VT and AMD-V are what? Answer: hardware assisted virtualization extensions.
12. Which is NOT true of OS level virtualization: no hypervisor, shared kernel, own kernel per container, low overhead? Answer: own kernel per container.
13. Containers on one host share what? Answer: the OS kernel, their security weakness.
14. OS level virtualization is also called what? Answer: containerization.
15. Which suits consolidating servers sharing one OS? Answer: OS level virtualization.
16. The JVM is which technique? Answer: programming language level virtualization.
17. Wine is which technique? Answer: application level virtualization.
18. Which is NOT an advantage: isolation, rapid provisioning, lower energy use, guest latency? Answer: guest latency, a disadvantage.
19. Xen runs the hypervisor where? Answer: ring 0 in domain 0, guests in ring 1 in domain U.
20. Which pairing is correct: Xen with full, VMware with para, Xen with para, KVM with containers? Answer: Xen with paravirtualization.

## If you only remember five things

1. Virtualization is software faking hardware, and its three parts are guest, virtualization layer and host.
2. Type 1 runs on bare metal for speed and control. Type 2 runs on a host OS for compatibility.
3. Full translates and traps, para uses hypercalls and a patched kernel, hardware assisted uses root and non root modes.
4. OS level virtualization has no hypervisor, shares one kernel, trading flexibility and isolation for near zero overhead.
5. Every benefit, isolation, pooling, migration or fast provisioning, costs overhead, attack surface and management complexity.
