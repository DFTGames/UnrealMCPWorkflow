---
tags:
  - gdd
  - technical
status: draft
updated: 2026-12-13
---

# EOS Setup

What has to exist in the **Epic Developer Portal** before the game can sign anybody in or file a score. None of it is in the project's code, and none of it can be done from the editor. The design is in [[Scoring]]; the engine side is in [[Technical Design]].

**The EOS product already exists.** The steps below are the parts of it the game depends on; tick them off as each is confirmed in the portal.

## Where the ids and the secret are
**`DoNotCommit/EOS-Secrets.txt`**, at the project root, holds the product id, client id, client secret, application id (Epic Account Services), and the development sandbox and deployment ids. It is the only place they are written down.
- **Point at it, never copy from it** into anything version control can reach: not this vault, not the repository's config files, not code, not a commit message. The `DoNotCommit/` folder is ignored by git.
- **When the EOS integration is built**, the values will go in a config file whose name contains `Secrets` (for example `Config/EOSSecrets.ini`), filled from that file on each machine. **No engine config layer reads such a file**, so the integration has to load it itself before the EOS plugin reads its settings. The project's `.gitignore` already ignores any `*Secrets*` file under `Config/`, except a `*Secrets*.template.ini`, which is the template the repository will carry with the keys and empty values. The values never go in `DefaultEngine.ini` or any other committed config. Live sandbox and deployment ids, when a release needs them, go in `EOS-Secrets.txt` too.
- **Keeping them out of the repository does not keep them out of the game.** Whatever the client needs to talk to EOS, the client secret included, ships inside the packaged build. That is normal for an EOS game client, and it is why its client policy grants only what a player's game needs ([[#2. Client credentials]]).
- The `.gitignore` protects only if the repository is created at the project root (`Yass2026UE`), not inside one of its folders.

## 1. Product, sandbox and deployment
- [x] The **product id**, the development **sandbox id** and **deployment id** are recorded ([[#Where the ids and the secret are]]). Development builds use the development sandbox; a public release needs its live sandbox and deployment, which are not recorded yet.

## 2. Client credentials
- [ ] A **client** under Product Settings, with a client policy that allows the game client to use **Connect**, **Stats** and **Leaderboards** (reading leaderboards and ingesting its own stats).
- [x] The **client id** and **client secret** are recorded ([[#Where the ids and the secret are]]). This project's repository may become public as tutorial material, so they are never committed.

## 3. Epic Account Services
- [ ] An **application** under Epic Account Services, linked to the client above. Its application id is recorded ([[#Where the ids and the secret are]]).
- [ ] Its **brand settings** completed (name, links, privacy policy), since players see them on the sign-in page. They are not needed for development sign-in. _To confirm in the portal: whether they need a verified domain on the organisation._
- [ ] The brand settings **submitted for Epic's brand review and approved**. Until then only Epic accounts that are members of the Developer Portal organisation can sign in; anybody else is refused with "Application Access Restricted".
- [ ] **Permissions:** basic profile only. The game needs the display name and nothing else.
- [ ] Its **linked clients** include the game client, so the account portal sign-in works.

## 4. Stats
- [ ] Six stats, one per mode and difficulty. Each holds the player's **best run** on its board, so its aggregation is **Max**: a worse run filed later cannot lower it. Stat values are 32-bit integers, which holds any score this game can make.

| Stat id | Aggregation |
| ------- | ----------- |
| `campaign_cadet` | Max |
| `campaign_pilot` | Max |
| `campaign_ace` | Max |
| `endless_cadet` | Max |
| `endless_pilot` | Max |
| `endless_ace` | Max |

## 5. Leaderboards
- [ ] Six leaderboards with the **same ids**, each ranking its stat of that name, highest first, with no end date, and with its own aggregation also set to **Max**. The stat each leaderboard ranks is chosen explicitly when it is created: sharing an id is a naming convention and links nothing by itself. **The ids are fixed**: renaming one orphans every score filed under it.

## 6. Checks before a release
- [ ] A signed-in development build files a run and sees it on the board.
- [ ] An Epic account that is **not** a member of the organisation can sign in (the brand review is approved).
- [ ] The lowercase stat and leaderboard ids are read and written correctly through the engine's EOS plugin. _Unconfirmed reports say Online Subsystem EOS mishandles ids that are not upper case; check it with the first integration and change the ids before any score is filed, never after._
- [ ] Sign-in and the EOS overlay both work in a build run outside the Epic Games Store, on a machine without the Epic launcher, with the EOS bootstrapper shipped with the build. _To confirm with the first build: whether the account portal falls back to the system browser when the overlay is unavailable._
- [ ] Signing out and back in as somebody else shows the second player's own runs.
- [ ] A build with the network unplugged plays the whole game and shows the local best runs, saying so ([[Scoring]]).

Back to [[00 GDD Home]]
