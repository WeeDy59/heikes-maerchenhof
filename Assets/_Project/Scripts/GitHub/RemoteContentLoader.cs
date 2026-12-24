using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using UnityEngine;
using UnityEngine.Networking;

namespace HeikesMaerchenhof
{
    [Serializable] public class RemoteLetter { public string id = "", text = "", from = "", since = "", until = ""; public string giftItem = ""; public int giftAmount; }
    [Serializable] public class RemoteQuest { public string id = "", giver = "", title = "", start = "", done = ""; public GoalData goal = new GoalData(); public int taler, ep; }
    [Serializable] public class RemoteContent { public int version; public List<RemoteLetter> letters = new List<RemoteLetter>(); public List<RemoteQuest> quests = new List<RemoteQuest>(); }

    /// <summary>
    /// Lädt Überraschungsbriefe und Bonusaufgaben aus content/remote_content.json des GitHub-Projekts.
    /// Alles wird geprüft; der letzte gute Stand bleibt auch ohne Internet erhalten.
    /// </summary>
    public class RemoteContentLoader : MonoBehaviour
    {
        private static string CacheFile { get { return Path.Combine(SaveManager.Folder, "remote_content.json"); } }
        private RemoteContent content;

        private IEnumerator Start()
        {
            GitHubConfig c = GitHubUpdateChecker.Config;
            if (File.Exists(CacheFile)) content = Parse(ReadCache());
            if (c.enableRemoteContent && !string.IsNullOrEmpty(c.repoOwner) && !string.IsNullOrEmpty(c.repoName))
            {
                using (UnityWebRequest r = UnityWebRequest.Get("https://raw.githubusercontent.com/" + c.repoOwner + "/" + c.repoName + "/" + c.branch + "/content/remote_content.json"))
                {
                    r.timeout = 5;
                    yield return r.SendWebRequest();
                    if (r.result == UnityWebRequest.Result.Success)
                    {
                        RemoteContent fresh = Parse(r.downloadHandler.text);
                        if (fresh != null)
                        {
                            content = fresh;
                            try { File.WriteAllText(CacheFile, r.downloadHandler.text); }
                            catch (Exception e) { Debug.LogWarning("Überraschungspost konnte nicht gemerkt werden: " + e.Message); }
                        }
                    }
                }
            }
            if (content == null) yield break;
            // Erst zustellen, wenn gerade nichts anderes erzählt wird.
            yield return new WaitForSecondsRealtime(3f);
            while (!GameManager.Ready || !GameManager.Save.letterRead || UIWindow.AnyOpen || DialogueSystem.Busy || GameManager.Save.questIndex < 1 && GameManager.Save.chapter == 1) yield return new WaitForSecondsRealtime(2f);
            Deliver();
        }

        private static string ReadCache()
        {
            try { return File.ReadAllText(CacheFile); }
            catch (Exception) { return ""; }
        }

        public static RemoteContent Parse(string json)
        {
            if (string.IsNullOrEmpty(json) || json.Length > 200000) return null;
            try
            {
                RemoteContent c = JsonUtility.FromJson<RemoteContent>(json);
                if (c == null || c.version < 1) return null;
                c.letters.RemoveAll(l => string.IsNullOrEmpty(l.id) || string.IsNullOrEmpty(l.text) || l.text.Length > 900);
                c.quests.RemoveAll(q => string.IsNullOrEmpty(q.id) || !ValidGoal(q.goal) || q.giver != "puenktchen" && GameDatabase.Friend(q.giver) == null);
                return c;
            }
            catch (Exception) { return null; }
        }

        private static bool ValidGoal(GoalData g)
        {
            if (g == null || g.amount < 1 || g.amount > 999) return false;
            string[] ok = { "harvest", "water", "craft", "collect", "feed", "pet", "sell", "order", "clear", "plant" };
            if (Array.IndexOf(ok, g.type) < 0) return false;
            if (g.target == null) g.target = "";
            return g.target.Length == 0 || (g.type == "feed" ? GameDatabase.Animal(g.target) != null : GameDatabase.Item(g.target) != null);
        }

        private void Deliver()
        {
            SaveData s = GameManager.Save;
            foreach (RemoteQuest q in content.quests)
            {
                if (s.readLetters.Contains("q_" + q.id) || s.sideQuests.Count >= 4) continue;
                s.readLetters.Add("q_" + q.id);
                s.sideQuests.Add(new SideQuestState { giver = q.giver, title = q.title, start = q.start, done = q.done, goal = q.goal, taler = Mathf.Clamp(q.taler, 0, 20000), ep = Mathf.Clamp(q.ep, 0, 20000) });
                EventBus.RaiseToast("Eine besondere Aufgabe ist angekommen: " + q.title, "icon_brief");
            }
            foreach (RemoteLetter letter in content.letters)
            {
                RemoteLetter l = letter;
                if (s.readLetters.Contains(l.id) || NotYet(l.since) || Expired(l.until)) continue;
                LetterUI.Show(l.text + (l.from.Length > 0 ? "\n\n" + l.from : ""), () =>
                {
                    if (s.readLetters.Contains(l.id)) return;
                    s.readLetters.Add(l.id);
                    bool known = l.giftItem == "taler" || l.giftItem == "stars" || GameDatabase.Item(l.giftItem) != null;
                    if (known && l.giftAmount > 0)
                    {
                        int n = Mathf.Clamp(l.giftAmount, 1, l.giftItem == "taler" ? 20000 : 50);
                        DailyRewardSystem.Give(l.giftItem, n);
                        EventBus.RaiseToast("Im Umschlag war noch etwas: " + n + " " + (l.giftItem == "taler" ? "Hof-Taler" : l.giftItem == "stars" ? "Sternentaler" : GameDatabase.ItemName(l.giftItem, n)), Art.ItemSprite(l.giftItem));
                    }
                    GameManager.SaveSoon();
                });
                break;
            }
            EventBus.RaiseQuests();
            GameManager.SaveSoon();
        }

        private static bool NotYet(string since)
        {
            DateTime d;
            return DateTime.TryParseExact(since, "yyyy-MM-dd", System.Globalization.CultureInfo.InvariantCulture, System.Globalization.DateTimeStyles.None, out d) && GameTime.LocalNow.Date < d;
        }

        private static bool Expired(string until)
        {
            DateTime d;
            return DateTime.TryParseExact(until, "yyyy-MM-dd", System.Globalization.CultureInfo.InvariantCulture, System.Globalization.DateTimeStyles.None, out d) && GameTime.LocalNow.Date > d;
        }
    }
}
