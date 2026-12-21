#!/usr/bin/env python3
"""Rebuild the pluton TOS packages deterministically into dist/."""
import gzip, hashlib, io, json, re, tarfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
KEY = 'pluton'; APP_ID = 'pluton-fe2131art'; VERSION = '0.25.0-2'
HOST_PORT = 19459; PUBLISHER = 'fe2131-art'
HELP_URL = 'https://docs.usepluton.com'; OFFICIAL_URL = 'https://usepluton.com'
CATEGORY = 'Utilities'
PLATFORMS = ("x86_64", "aarch64")
DISCLOSURE = ' Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-pluton#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the Apache-2.0 licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-pluton (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: endpoints this package calls are https://api.github.com/repos/plutonhq/pluton/releases/latest (release check when you open the web UI while logged in, cached 6 hours, United States; no data is sent, only the request itself), https://dl.usepluton.com (update scripts, only when an authenticated user clicks the update button; no data is sent), and https://pluton.b-cdn.net (product images on the Pro upgrade pages only; no data is sent) -- there is no setting to turn the release check off in upstream source. The server sends no telemetry and no analytics (no PostHog, Sentry or similar in upstream source). Backup data leaves the NAS only when you configure a backup plan: restic then writes encrypted, deduplicated snapshots, via rclone, to the storage destination you choose (local disk or one of 70+ cloud providers such as Amazon S3, Backblaze B2, Google Drive or OneDrive); the destination, its region and its credentials are yours, and Pluton sends only your encrypted backup data there. The packager sets no destination, so in this package a plan with no destination configured sends nothing. Event notifications (email via your SMTP server, Slack, Discord, NTFY) are sent only to the endpoints you configure, and only when a backup event occurs. Links in the UI point to docs.usepluton.com, usepluton.com, github.com and the restic/rclone documentation pages, which your browser contacts only if you click them. This package is the free open-source (core) edition of Pluton; the paid Pro/Plus editions are separate products. Login is required: the first start generates a random admin username, password and encryption key, saved as credentials.txt in the app data folder (mode 600); there are no default credentials. If the TOS data folder is not writable by user 1000, the app starts from a temporary folder inside the container (/tmp/pluton-live) so it still runs; data there does not survive an app upgrade -- make the data folder writable by user 1000 for persistent storage. The connection is plain HTTP on port 19459 (the app has no TLS option upstream; reach it over HTTPS only through the TOS reverse proxy), so keep port 19459 on a trusted LAN only and never expose it directly to the internet. Review note (T1): the bundled image 0.25.0 is the latest upstream release (checked 2026-12-21), so its HIGH 71 / CRITICAL 1 CVEs cannot be fixed by upgrading yet; they will be addressed when upstream releases a newer version. This package is not affiliated with or endorsed by the Pluton project (plutonhq).'
def config_ini(platform):
    cfg = {"id": APP_ID, "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": PUBLISHER, "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True, "open_path": True, "resize": True, "maxmin": True,
        "width": 0, "height": 0, "help": HELP_URL, "version": VERSION,
        "beta": False, "low_version": "TOS7.0", "category": [CATEGORY],
        "depend": ["DockerEngine"], "relation": ["docker", "DockerEngine"],
        "platform": platform, "official": OFFICIAL_URL,
        "application_type": "docker", "system_id": "", "package": "",
        "compose_project": APP_ID, "user": APP_ID,
        "allow_open_in_mobile": False}
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"
def inject(lang):
    block = DISCLOSURE.replace('"', "'")
    out = []
    for line in lang.splitlines():
        m = re.match(r'^(\s*descript\s*=\s*")(.*)("\s*)$', line)
        if m and "Privacy policy:" not in m.group(2):
            line = m.group(1) + m.group(2) + block + m.group(3)
        else:
            m2 = re.match(r"^(\s*descript\s*=\s*)(\S.*)$", line)
            if m2 and "Privacy policy:" not in m2.group(2):
                line = m2.group(1) + m2.group(2) + block
        out.append(line)
    return "\n".join(out) + ("\n" if lang.endswith("\n") else "")
def render_files(platform):
    src = ROOT / "src" / KEY
    lang = (src / f"{KEY}.lang").read_text(encoding="utf-8")
    assert "__PUBLISHER__" in lang
    lang = inject(lang).replace("__PUBLISHER__", PUBLISHER)
    compose = (src / "docker-compose.yml").read_text(encoding="utf-8")
    assert "__APP_ID__" in compose
    compose = compose.replace("__APP_ID__", APP_ID)
    icon = (src / f"{KEY}.svg").read_bytes()
    return {"config.ini": config_ini(platform), f"{APP_ID}.lang": lang,
            f"{APP_ID}.svg": icon, "docker-compose.yml": compose}
def write_tar(tar_path, files):
    with open(tar_path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name]
                    if isinstance(data, str):
                        data = data.encode("utf-8")
                    info = tarfile.TarInfo(name)
                    info.size = len(data); info.mtime = 0
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""; info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))
def main():
    for platform in PLATFORMS:
        out = ROOT / "dist" / platform
        out.mkdir(parents=True, exist_ok=True)
        tar_path = out / f"{KEY}_{platform}.tar.gz"
        write_tar(tar_path, render_files(platform))
        print(tar_path, hashlib.sha256(tar_path.read_bytes()).hexdigest())
if __name__ == "__main__":
    main()
