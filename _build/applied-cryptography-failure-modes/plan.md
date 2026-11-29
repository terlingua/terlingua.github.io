# Plan — Applied Cryptography Primitives: How They Break

Slug `applied-cryptography-failure-modes`, author `terlingua-team`, date 2026-11-27. 7 chapters, 29 sections, 6 questions each (174). `s` is the global section number used by the answer-position rule. Every section: ≥2 compute/trace questions (C), ≥1 what-is-wrong question (W), at most one dated question (D), the rest conceptual/scenario.

## 01-threat-models-entropy-and-timing-leaks

| s | File | Learning goal | Question concepts |
|---|------|---------------|-------------------|
| 1 | 01-kerckhoffs-and-attacker-models.md | State Kerckhoffs's principle and classify attackers by capability | what must stay secret (key only); passive vs active attacker from a scenario; chosen-plaintext vs chosen-ciphertext oracle identification; (W) proprietary secret algorithm design; (C) bits added by choosing secretly among 1,024 algorithms; (C) bits in a 4-word Diceware passphrase |
| 2 | 02-csprng-versus-general-purpose-prng.md | Pick a CSPRNG and explain why seeded PRNGs are predictable | why `new Random(seed)` tokens are predictable; (C) search space of a seconds-since-midnight seed; MT19937 state recovery from 624 outputs; (W) `Math.random()` reset token; which APIs are CSPRNGs (multiple); (C) modulo bias of `byte % 10` |
| 3 | 03-entropy-and-brute-force-arithmetic.md | Convert key spaces to bits and bits to attack time | (C) time to exhaust 2^80 at 10^12/s; (C) expected tries vs worst case; (C) entropy of an 8-char lowercase+digit password; (W) AES-256 key derived from a 6-digit PIN; (C) multi-target cost with 2^20 keys; hex/base64 length vs entropy |
| 4 | 04-timing-leaks-and-constant-time-comparison.md | Explain early-exit timing leaks and use constant-time comparison | (C) guesses with a per-byte leak for a 16-byte tag; (W) `==` on HMAC tags; what `FixedTimeEquals` does with unequal lengths; why random delays do not fix leaks (C: samples scale with (σ/δ)^2); which comparisons need constant time (multiple); double-HMAC comparison idea |

## 02-symmetric-encryption-and-mode-failures

| s | File | Learning goal | Question concepts |
|---|------|---------------|-------------------|
| 5 | 01-block-ciphers-padding-and-ecb.md | Explain PRP blocks, PKCS#7 padding and ECB leakage | (C) PKCS#7 padding of 13 and 16 bytes; (C) which ECB blocks repeat for a given plaintext; (W) ECB cut-and-paste of role blocks; AES-256 block size is still 128 bits; deterministic encryption leaks equality (multiple); (D) .NET/Web Crypto mode availability as API design |
| 6 | 02-cbc-ivs-and-padding-oracles.md | Trace CBC and explain IV requirements and padding oracles | (C) effect of flipping a bit in C1 on P1 and P2; (C) IV bit flip changes P1; (W) static IV leaks common prefixes; predictable IV + chosen plaintext; what a padding oracle needs; (C) worst-case queries per block (16 × 256) |
| 7 | 03-ctr-keystreams-and-nonce-reuse.md | Show CTR as a keystream and why nonce reuse breaks it | (C) recover P2 from C1, C2, P1 bytes; (C) counter-block overlap between two messages; (W) static nonce in a loop; what C1 XOR C2 reveals; ciphertext length equals plaintext length; (multiple) safe nonce strategies |
| 8 | 04-malleability-and-encryption-without-integrity.md | Show bit-flipping on unauthenticated ciphertext and why checksums fail | (C) XOR delta to turn `1` into `9`; (W) AES-CTR cookie `role=user`; (C) CBC IV flip to change first-block byte; CRC32 under encryption is linear; "decrypts fine" is not integrity; (multiple) designs that detect tampering |

## 03-hashes-macs-and-birthday-bounds

| s | File | Learning goal | Question concepts |
|---|------|---------------|-------------------|
| 9 | 01-preimage-second-preimage-and-collisions.md | Match hash properties to uses and generic costs | property needed by signed download vs commitment; (C) collision cost of SHA-256 truncated to 64 bits; (C) reversing SHA-256 of a 6-digit code; (W) dedup keyed by MD5; chosen-prefix collisions and certificates; (D) SHA-1 retirement |
| 10 | 02-birthday-bounds-and-random-nonces.md | Compute collision probabilities with p ≈ 1 − exp(−n²/2N) | (C) 2^48 random 96-bit nonces; (C) draws for 50% (1.1774·√N); (C) 64-bit block cipher (Sweet32) data volume; (C) 64-bit random IDs at 10^9; (W) random 32-bit nonce; why 192-bit XChaCha20 nonces can be random |
| 11 | 03-length-extension-and-hmac.md | Explain length extension and why HMAC resists it | why `SHA256(key‖m)` is forgeable; (C) SHA-256 padding block count for 55 vs 56 bytes; (C) HMAC long-key pre-hash rule; (W) MAC = SHA256(secret + body); (multiple) constructions immune to length extension; HMAC test vector (RFC 4231 case 2) |
| 12 | 04-composing-encryption-and-macs.md | Order encryption and MAC correctly | which composition is generically secure; (multiple) what the MAC must cover; (W) verify-after-decrypt-and-unpad; Encrypt-and-MAC leaks equality; (C) EtM stored length; key separation |
| 13 | 05-aead-nonce-reuse-and-misuse-resistance.md | Use AEAD correctly and know what nonce reuse costs | (C) AES-GCM output size; (multiple) consequences of GCM nonce reuse; H = E_K(0) and forgery; (C) deterministic nonce capacity of a 64-bit counter field; associated data binds context; (W) short 32-bit tags (C forgery 2^-32); SIV behaviour under reuse |

## 04-asymmetric-primitives-and-key-exchange

| s | File | Learning goal | Question concepts |
|---|------|---------------|-------------------|
| 14 | 01-hybrid-and-envelope-encryption.md | Explain why public-key encryption wraps symmetric keys | why hybrid; (C) RSA-OAEP max message for 2048/SHA-256 = 190 bytes; (W) chunked RSA encryption of a file; envelope rotation re-wraps DEKs; KEM vs encrypting a chosen key; (C) storage overhead of a wrapped DEK |
| 15 | 02-diffie-hellman-authentication-and-forward-secrecy.md | Run toy DH, explain MITM and forward secrecy | (C) toy DH shared secret (p=23, g=5); (C) MITM ends with two keys; what authenticates DH; (W) accepting peer key 1; forward secrecy after key theft; (multiple) what static DH loses |
| 16 | 03-textbook-rsa-signatures-and-padding.md | Show why textbook RSA fails and what OAEP/PSS fix | (C) toy RSA encrypt 65 → 2790; (C) malleability: multiply by 2^e; determinism with small message spaces; (multiple) signatures vs MACs; (W) PKCS#1 v1.5 encryption with distinguishable errors; sign vs encrypt key roles |
| 17 | 04-key-sizes-and-the-quantum-threat.md | Read strength equivalences and quantum impact | (C) RSA-2048 = 112-bit; (C) Grover on AES-128 ≈ 2^64 sequential; (multiple) what Shor breaks; harvest-now-decrypt-later triage; P-256 vs RSA-3072; (D) FIPS 203/204/205 names |

## 05-password-storage-and-key-derivation

| s | File | Learning goal | Question concepts |
|---|------|---------------|-------------------|
| 18 | 01-why-fast-hashes-fail-for-passwords.md | Quantify offline cracking against fast hashes | (C) crack time 36^8 at 10^10/s; (C) slowdown from a 100 ms hash; why salt does not slow a single guess; (W) SHA-512(salt+pw); reversible encryption of passwords; online vs offline attacks |
| 19 | 02-salts-peppers-and-precomputation.md | Explain salts, rainbow tables and peppers | (C) cost of attacking 10^6 unsalted vs salted users; salt need not be secret; (W) global constant salt; username as salt; (multiple) pepper limits; (C) salt length collision odds |
| 20 | 03-work-factors-and-memory-hard-kdfs.md | Tune PBKDF2, bcrypt, scrypt, Argon2id | (C) bcrypt cost 12 vs 10; (C) scrypt memory 128·N·r; (W) bcrypt 72-byte truncation; why memory-hardness hurts GPUs; (C) Argon2 m in KiB; (D) OWASP minimums |
| 21 | 04-hkdf-and-password-hash-migration.md | Use HKDF correctly and migrate legacy hashes | (C) HKDF max output 255·HashLen; HKDF is not a password hash; info for domain separation; (multiple) migration from unsalted MD5; (C) parse a PHC string; (W) HKDF on a password; passkeys remove server secrets |

## 06-web-security-invariants

| s | File | Learning goal | Question concepts |
|---|------|---------------|-------------------|
| 22 | 01-origins-and-the-same-origin-policy.md | Compare origins and know what SOP blocks | (C) count same-origin URLs; default ports; site vs origin; SOP blocks reading not sending; cookies ignore ports; (D) `document.domain` |
| 23 | 02-cors-what-it-enforces-and-what-it-does-not.md | Trace CORS decisions | (multiple) which requests preflight; (C) trace credentialed response with `*`; (W) reflecting Origin with credentials; CORS is not authorization; `null` origin; `Vary: Origin` |
| 24 | 03-csrf-and-samesite-cookies.md | Explain CSRF and SameSite | (C) which cookies a cross-site POST carries; Lax top-level GET; (W) state-changing GET with Lax; token validation; same-site subdomain attacker; (D) default SameSite |
| 25 | 04-xss-httponly-and-cookie-prefixes.md | Bound what HttpOnly, Secure and prefixes do | XSS defeats CSRF tokens; HttpOnly scope; (C) `__Host-` acceptance trace; (W) JWT in localStorage + XSS; (multiple) Secure/Domain/Path effects; (C) cookie tossing from subdomain |
| 26 | 05-jwt-validation-pitfalls.md | Validate JWTs safely | (C) decode payload base64url; `alg: none`; (W) RS256/HS256 confusion; (C) `exp` check against a time; (multiple) claims to validate; JWS is not encryption |

## 07-cross-chapter-review-and-vulnerability-triage

| s | File | Learning goal | Question concepts |
|---|------|---------------|-------------------|
| 27 | 01-triage-symmetric-designs.md | Triage cipher-mode and MAC flaws | static-IV CBC + no MAC; `SHA256(key+msg)` + `==`; random-nonce GCM volume; CTR counter reuse across restarts; MtE padding oracle; ECB tokens |
| 28 | 02-triage-secrets-randomness-and-passwords.md | Triage randomness, timing and password flaws | `Math.random()` tokens; fast-hash passwords with `==`; PBKDF2 low iterations + global salt; HKDF on passwords; textbook RSA; unauthenticated DH |
| 29 | 03-triage-web-trust-boundaries.md | Triage CORS, cookie and JWT flaws | reflected CORS + credentials; JWT alg confusion; SameSite=None without token; XSS + localStorage; cookie Domain too broad; CORS as authz |
