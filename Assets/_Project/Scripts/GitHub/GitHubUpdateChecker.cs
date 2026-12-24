using System;
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Networking;

namespace HeikesMaerchenhof
{
    [Serializable] public class GitHubConfig { public string repoOwner = "", repoName = "", branch = "main"; public bool enableUpdateCheck, enableRemoteContent; }
    [Serializable] public class ReleaseAsset { public string name = "", browser_download_url = ""; }
    [Serializable] public class ReleaseInfo { public string tag_name = "", body = "", html_url = ""; public bool prerelease; public List<ReleaseAsset> assets = new List<ReleaseAsset>(); }

    /// <summary>Schaut leise bei GitHub nach einer neueren Version. Ohne Internet passiert einfach nichts.</summary>
    public class GitHubUpdateChecker : MonoBehaviour
    {
        public static GitHubUpdateChecker Instance { get; private set; }
        private static bool checkedOnce;
        private bool running;

        private void Awake() { Instance = this; }
        private void OnDestroy() { if (Instance == this) Instance = null; }

        public static GitHubConfig Config { get { return GameDatabase.Load<GitHubConfig>("github_config"); } }

        public void Check(bool manual)
        {
            if (running || checkedOnce && !manual) return;
            GitHubConfig c = Config;
            if (!c.enableUpdateCheck || string.IsNullOrEmpty(c.repoOwner) || string.IsNullOrEmpty(c.repoName))
            {
                if (manual) EventBus.RaiseToast("Du spielst Version " + Application.version + ". Die Update-Suche ist noch nicht eingerichtet.", "icon_download");
                return;
            }
            StartCoroutine(Ask(c, manual));
        }

        private IEnumerator Ask(GitHubConfig c, bool manual)
        {
            running = true;
            checkedOnce = true;
            using (UnityWebRequest r = UnityWebRequest.Get("https://api.github.com/repos/" + c.repoOwner + "/" + c.repoName + "/releases/latest"))
            {
                r.timeout = 5;
                r.SetRequestHeader("Accept", "application/vnd.github+json");
                r.SetRequestHeader("User-Agent", "HeikesMaerchenhof");
                yield return r.SendWebRequest();
                running = false;
                if (r.result != UnityWebRequest.Result.Success)
                {
                    if (manual) EventBus.RaiseToast("Gerade ist keine Verbindung möglich. Dein Hof läuft auch ohne Internet weiter.", "icon_download");
                    yield break;
                }
                ReleaseInfo info = Parse(r.downloadHandler.text);
                if (info == null || !IsNewer(info.tag_name, Application.version))
                {
                    if (manual) EventBus.RaiseToast("Dein Märchenhof ist auf dem neuesten Stand.", "icon_haken");
                    yield break;
                }
                string link = ApkLink(info);
                while (UIWindow.AnyOpen || DialogueSystem.Busy) yield return new WaitForSecondsRealtime(1f);
                if (UpdatePopupUI.Instance != null) UpdatePopupUI.Instance.Show(info.tag_name.TrimStart('v', 'V'), info.body, link);
            }
        }

        public static ReleaseInfo Parse(string json)
        {
            try
            {
                ReleaseInfo i = JsonUtility.FromJson<ReleaseInfo>(json);
                return i == null || string.IsNullOrEmpty(i.tag_name) ? null : i;
            }
            catch (Exception) { return null; }
        }

        public static string ApkLink(ReleaseInfo info)
        {
            foreach (ReleaseAsset a in info.assets) if (a.name.EndsWith(".apk", StringComparison.OrdinalIgnoreCase) && a.browser_download_url.StartsWith("https://github.com/")) return a.browser_download_url;
            return info.html_url;
        }

        /// <summary>Vergleicht Versionen wie 1.10.0 und 1.9.3 nach Zahlen, nicht nach Buchstaben.</summary>
        public static bool IsNewer(string remote, string local)
        {
            int[] a = Numbers(remote);
            int[] b = Numbers(local);
            for (int i = 0; i < 3; i++) if (a[i] != b[i]) return a[i] > b[i];
            return false;
        }

        private static int[] Numbers(string v)
        {
            var n = new int[3];
            string core = (v ?? "").Trim().TrimStart('v', 'V').Split('-', '+')[0];
            string[] p = core.Split('.');
            for (int i = 0; i < 3 && i < p.Length; i++) int.TryParse(p[i], out n[i]);
            return n;
        }
    }
}
