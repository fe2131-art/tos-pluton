# pluton for TOS 7 (TerraMaster App Center package)

A TOS 7 Docker application package for pluton 0.25.0,
packaged unmodified from the official upstream Docker image.
Official site: https://usepluton.com
Help / documentation: https://docs.usepluton.com
Source repository: https://github.com/fe2131-art/tos-pluton
Publisher: fe2131-art

## Package contents

The submitted package (`pluton-fe2131art.tar.gz`, attached to this
repository's Releases) contains exactly four files at the root:
`config.ini`, `pluton-fe2131art.lang`, `pluton-fe2131art.svg` and
`docker-compose.yml`, per Chapter 9 of the TOS 7 Application
Development Guide. This repository holds the package sources
(`src/`), the build script (`build_packages.py`) and the upstream
licence text (`upstream-LICENSE.txt`).

## Privacy policy

Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-pluton#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the Apache-2.0 licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-pluton (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: when you open the web UI while logged in, it checks GitHub for the latest Pluton release (https://api.github.com/repos/plutonhq/pluton/releases/latest, cached 6 hours; no data is sent, only the request itself) -- there is no setting to turn this check off in upstream source. The server sends no telemetry and no analytics (no PostHog, Sentry or similar in upstream source). Backup data leaves the NAS only when you configure a backup plan: restic then writes encrypted, deduplicated snapshots, via rclone, to the storage destination you choose (local disk or one of 70+ cloud providers such as Amazon S3, Backblaze B2, Google Drive or OneDrive); the destination, its region and its credentials are yours, and Pluton sends only your encrypted backup data there. The packager sets no destination, so in this package a plan with no destination configured sends nothing. Event notifications (email via your SMTP server, Slack, Discord, NTFY) are sent only to the endpoints you configure, and only when a backup event occurs. The restic/rclone update buttons in the UI download update scripts from https://dl.usepluton.com, but only when an authenticated user clicks them; this package does not use them. The built frontend loads images from https://pluton.b-cdn.net only when you open the Pro upgrade pages in the UI (product images; no data is sent). Links in the UI point to docs.usepluton.com, usepluton.com, github.com and the restic/rclone documentation pages, which your browser contacts only if you click them. This package is the free open-source (core) edition of Pluton; the paid Pro/Plus editions are separate products. Login is required: the first start generates a random admin username, password and encryption key, saved as credentials.txt in the app data folder (mode 600); there are no default credentials. The connection is plain HTTP on port 19459, so keep port 19459 on a trusted LAN only and never expose it directly to the internet. This package is not affiliated with or endorsed by the Pluton project (plutonhq).

## Licence

Upstream licence: Apache-2.0
(full text in `upstream-LICENSE.txt`). This packaging is not
affiliated with or endorsed by the upstream project; all
trademarks belong to their owners.

## Third-party API disclosure

Third-party API disclosure: when you open the web UI while logged in, it checks GitHub for the latest Pluton release (https://api.github.com/repos/plutonhq/pluton/releases/latest, cached 6 hours; no data is sent, only the request itself) -- there is no setting to turn this check off in upstream source. The server sends no telemetry and no analytics (no PostHog, Sentry or similar in upstream source). Backup data leaves the NAS only when you configure a backup plan: restic then writes encrypted, deduplicated snapshots, via rclone, to the storage destination you choose (local disk or one of 70+ cloud providers such as Amazon S3, Backblaze B2, Google Drive or OneDrive); the destination, its region and its credentials are yours, and Pluton sends only your encrypted backup data there. The packager sets no destination, so in this package a plan with no destination configured sends nothing. Event notifications (email via your SMTP server, Slack, Discord, NTFY) are sent only to the endpoints you configure, and only when a backup event occurs. The restic/rclone update buttons in the UI download update scripts from https://dl.usepluton.com, but only when an authenticated user clicks them; this package does not use them. The built frontend loads images from https://pluton.b-cdn.net only when you open the Pro upgrade pages in the UI (product images; no data is sent). Links in the UI point to docs.usepluton.com, usepluton.com, github.com and the restic/rclone documentation pages, which your browser contacts only if you click them. This package is the free open-source (core) edition of Pluton; the paid Pro/Plus editions are separate products. Login is required: the first start generates a random admin username, password and encryption key, saved as credentials.txt in the app data folder (mode 600); there are no default credentials. The connection is plain HTTP on port 19459, so keep port 19459 on a trusted LAN only and never expose it directly to the internet. This package is not affiliated with or endorsed by the Pluton project (plutonhq).
