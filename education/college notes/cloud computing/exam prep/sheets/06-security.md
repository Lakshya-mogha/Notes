# W11 to W12: Cloud security

## What this covers

Cloud security as a subdomain of cyber security, the properties it protects, and the cryptography behind them. Then cloud threats, risks, challenges, the shared responsibility split across IaaS, PaaS and SaaS, and the governing frameworks.

## Definitions you must be able to state

- **Cloud security**: policies, controls, practices, tools and technologies securing cloud applications, storage, networks and infrastructure.
- **Cyber attack**: intentional effort to steal, expose, alter, disable or destroy data or assets via unauthorised access.
- **CIA triad**: confidentiality, only sender and intended receiver read a message; integrity, data unchanged in transit; availability, reliable access for authorised parties.
- **Authentication**: proves an individual is who they claim; end point authentication proves identity to a live party mid communication.
- **Non-repudiation**: assurance someone cannot deny the validity of something.
- **Resilience**: ability to prepare for, respond to, recover from an attack.
- **Privacy**: protection of personal information.
- **Vulnerability**: a flaw, bug, misconfiguration or weakness exposing assets to threats; technical such as code bugs, human such as a default password.
- **Threat**: what could exploit a vulnerability and damage confidentiality, integrity or availability; needs an adversary with opportunity or ability.
- **Risk**: probability of a harmful event costing an asset through exposure to threats. Vulnerability is the weakness, threat the actor, risk likelihood plus loss.
- **Authorisation**: not defined alone; appears only inside AAA and as identity and access control in the matrix.
- **Identity management**: no standalone definition; IAM is a challenge, an IaaS control and a CSaaS function.
- **Federation**: absent from the extraction; check the deck.
- **Encryption at rest and in transit**: neither defined. PaaS encrypts both, slide 49; failing to do so causes unauthorised access, slide 41. At rest means stored, in transit means moving, my gloss.
- **Key management**: not covered; only public, private, session and authentication keys appear.
- **Tenancy isolation**: multi-tenant storage serves many tenants from one infrastructure; the hypervisor isolates virtual machines.
- **Cloud compliance**: procedures and practices keeping a cloud environment aligned to governance rules.
- **Audit**: PaaS provides monitoring, logging and auditability across the development lifecycle, slide 49.
- **Misconfiguration**: setup errors leaving vulnerabilities open, leading cause of major breaches.
- **Insecure API**: weak authentication, authorization or encryption in an API, giving attackers a gateway.
- **Shadow IT**: cloud use circumventing standard IT approval.
- **Malware**: software to damage systems: Trojan horses, ransomware, spyware, scareware, rootkits, self-replicating worms.
- **Social engineering**: exploits human trust: phishing, spear phishing, business email compromise.
- **Man in the middle**: attacker sits between two parties to eavesdrop or impersonate.
- **DoS and DDoS**: flooding networks and servers until resources drain and service fails.
- **Advanced persistent threat**: sustained intrusion, undetected presence; advanced means custom tools and zero-days, persistent means months or years.
- **Zero-day exploit**: attacks an unpatched vendor flaw.
- **Insider threat**: attack from a current or former employee or contractor with access.

## Formulas and numbers

No formulas or numeric constants. Counts:

- Three fundamentals: confidentiality, integrity, availability. Four extras: authentication, non-repudiation, resilience, privacy.
- Four security categories: application, network, information, endpoint.
- Six malware types.
- Three CSF components: Core, Profiles, Tiers.
- Six CSF functions: Govern, Identify, Protect, Detect, Respond, Recover.
- Four CSF tiers: Partial, Risk-informed, Repeatable, Adaptive.
- Four frameworks: NIST CSF, FedRAMP, CSA STAR, ISO 27017.
- Twelve responsibility rows, seven CSaaS functions.

## Comparisons and traps

What breaks each.

| Property | Protects | Breaks on |
|---|---|---|
| Confidentiality | Who reads the message | Eavesdropping, MITM, plaintext |
| Integrity | Data unchanged in transit | Tampering, no hash check |
| Availability | Access for authorised parties | DoS and DDoS |
| Authentication | Proven identity | Sniffing, replay, impersonation |
| Non-repudiation | Denial of an act | No signature or audit log |
| Resilience | Prepare, respond, recover | No DR plan |

Symmetric versus asymmetric.

| Aspect | Symmetric | Asymmetric |
|---|---|---|
| Keys | One shared secret key | Public plus private key |
| Exposure | Both hold the same secret | Private key held by one side |
| Use | Fast, bulk data, session keys | Slower, signatures, key exchange |
| Algorithms | DES, Triple DES, AES | RSA, Diffie-Hellman, ECC |

Threats by origin, the usual NOT question.

| Threat | Origin | Trait |
|---|---|---|
| Zero-day exploit | External | Unpatched vendor flaw |
| Advanced persistent threat | External | Stealthy and sustained |
| Malware, phishing, DoS, SQLi, IoT | External | Opportunistic intrusion |
| Insider threat | Internal | Legitimate access |
| Misconfiguration | Internal, usually accidental | Public storage, open ports, defaults |
| Insecure API | Abuse of an internal flaw | Weak auth in the interface |

Trap: insider threat is the only internal item on slide 38; misconfiguration is internal by cause but on the risks slide.

Flips: physical security is CSP everywhere. Network and host are Both in IaaS, CSP from PaaS. Identity is User in IaaS and PaaS, CSP in SaaS. Endpoint is User except in SaaS, where it is Both.

## Twenty likely questions

1. Which is NOT a fundamental security requirement? Confidentiality, integrity, availability, non-repudiation.
Answer: Non-repudiation. Slide 16 lists it as an extra.

2. The deck defines integrity as:
Answer: Data must not be changed in transit. Narrower than usual.

3. Which property guarantees reliable access for authorised parties?
Answer: Availability. Slide 16 wording.

4. A bug in code that exposes data is a:
Answer: Technical vulnerability. The other branch is human.

5. Probability of a harmful event causing asset loss is:
Answer: Risk. Threat is the actor, vulnerability the weakness.

6. A default password is which vulnerability type?
Answer: Human. Paired with phishing email.

7. Which list is all asymmetric?
Answer: RSA, DH, ECC. DES, 3DES and AES are symmetric.

8. Which is NOT a NIST CSF core function? Govern, Identify, Protect, Audit.
Answer: Audit. The six are Govern, Identify, Protect, Detect, Respond, Recover.

9. Which gives message integrity without a shared secret?
Answer: A hash function. MAC adds the authentication key.

10. A MAC is the message digest combined with:
Answer: The authentication key. HMAC is standard.

11. Digital signatures use which cryptography?
Answer: Asymmetric. The sender signs with the private key.

12. PKI makes public keys trustworthy using:
Answer: A trusted Certification Authority and certificates.

13. Which end point solution still fails against replay?
Answer: Solution 3, shared key encryption. Solution 4 adds a nonce.

14. Which is NOT a cloud security threat on slide 38?
Answer: Supply chain compromise. The list is zero-day, APT, cyberattacks, insider.

15. A zero-day exploit targets:
Answer: An unpatched vendor flaw.

16. Which threat originates inside the organisation?
Answer: Insider threat, someone with legitimate access.

17. Which is NOT a source of cloud risk?
Answer: Mandatory MFA. Lack of MFA is the risk, not its presence.

18. In SaaS who owns identity and access control?
Answer: The CSP. Provider owns it at SaaS.

19. In IaaS who owns network security?
Answer: Both. Not CSP only until PaaS.

20. Which is NOT a NIST CSF tier?
Answer: Optimised. Tiers are Partial, Risk-informed, Repeatable, Adaptive.

## If you only remember five things

1. Confidentiality, integrity and availability are the fundamentals; authentication, non-repudiation, resilience and privacy are the extras.
2. Vulnerability is the weakness, threat is what exploits it, risk is the probability and the loss.
3. Symmetric uses one shared key for bulk data, asymmetric a public and private pair for signatures.
4. Misconfiguration leads to most breaches, and insider threat is the only internal item.
5. Responsibility slides toward the provider from IaaS to SaaS, but the customer still owns their data.
