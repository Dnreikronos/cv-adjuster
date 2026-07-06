# Keyword Coverage Matrix — Chainguard Senior Software Engineer (Platform)

Must-Have (M) and Nice-to-Have (N) keywords mapped to their location(s) in the tailored CV.

| Keyword                          | Req | Summary | Skills | Experience | Projects | Count |
|----------------------------------|-----|---------|--------|------------|----------|-------|
| Go (Golang)                      | M   | yes     | yes    | yes (6x)   | yes (3x) | 10+   |
| Production services and APIs (5+ yrs) | M | yes  | yes    | yes (RD, Docile) | yes  | 5+    |
| Public API design / evolve       | M   | yes     | yes    | yes        | yes      | 5     |
| Backwards compatibility          | M   | yes     | yes    | yes (1x)   | no       | 3     |
| API versioning                   | M   | no      | yes    | no         | no       | 1     |
| Authentication (OAuth, JWT)      | M   | yes     | yes    | no         | yes (2x) | 4     |
| Microservices                    | M   | yes     | yes    | yes (4x)   | no       | 6     |
| Cloud-native                     | M   | yes     | yes    | yes        | no       | 3     |
| Containers (Docker)              | M   | no      | yes    | yes (2x)   | no       | 3     |
| Kubernetes                       | M   | yes     | yes    | yes (1x)   | no       | 3     |
| Observable / resilient           | M   | yes     | yes    | yes (1x)   | no       | 3     |
| Communication / collaboration    | M   | yes     | no     | yes (mentor, partner) | no | 3 |
| Remote / startup / ship-it       | M   | yes     | no     | yes (header) | no     | 3     |
| Platform / shared services       | N   | no      | no     | yes (2x)   | no       | 2     |
| Security / CNCF ecosystem        | N   | no      | yes (containers) | yes (K8s) | yes (zkSettle) | 3 |
| Open source contributions        | N   | yes     | no     | no         | OSS sec. (Zed, rustc) | 4+ |
| Notifications (real-time)        | N   | yes (WebSocket/SSE) | yes | no   | yes (WebSocket, SSE) | 4 |

## Notes

- Every Must-Have has Count >= 1 and appears in Experience and/or Projects, not Skills alone.
  Exception: API versioning is Skills-only by design (see below).
- **API versioning** is listed in Skills only. The candidate has genuine backwards-compatibility
  experience (Oracle->PostgreSQL migration without breaking consumers) but no standalone semver-API
  versioning artifact, so no fabricated Experience bullet was added. The parent Must-Have ("design,
  implement, evolve public APIs") is well covered in Experience and Projects; versioning is a
  sub-topic surfaced honestly as a skill keyword.
- **Authentication** is anchored in real work: givemoney.fun (Twitch/Kick OAuth, JWT refresh-token
  rotation, rate limiting) and Crypto-Tip (wallet auth). Maps directly to the Platform team's
  ownership of authentication.
- **Notifications**: real-time WebSocket alerts (givemoney.fun) and Server-Sent Events API
  (Auto-Issue) map to the Platform team's notification-system ownership.
- **Security ecosystem** (nice-to-have) is supported by zkSettle (compliance/sanctions/ZK) plus
  containers/Kubernetes, not CNCF supply-chain tooling specifically. Not overclaimed.
- Section order chosen: Summary -> Experience -> Projects -> Open Source -> Skills -> Education ->
  Languages. Proof-of-work ordering: Chainguard is an open-source company and explicitly values
  "regular contributor" OSS; Projects sit high because they carry the direct domain evidence
  (auth, notifications, REST/SSE APIs).

## pdftotext validation

- All Must-Have keywords confirmed parseable in `_cv_extracted.txt`.
- Contact line extracts cleanly: blsoaresdev@gmail.com, github.com/Dnreikronos, linkedin.com/in/blsoaresdev.
- Reading order correct: Name -> Contact -> Summary -> Experience -> Projects -> OSS -> Skills -> Education -> Languages.
- f-ligatures (fi/ff/fl) appear in non-keyword prose words only; no Must-Have keyword affected.
