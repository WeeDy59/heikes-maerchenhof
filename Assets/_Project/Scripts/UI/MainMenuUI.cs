using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Hauptmenü vor Heikes Häuschen im Morgenlicht.</summary>
    public class MainMenuUI : MonoBehaviour
    {
        private RectTransform logo;
        private RectTransform[] petals;
        private Vector3[] fall;

        private void Start()
        {
            RectTransform root = UIFactory.Stretch("Menü", transform);
            root.SetAsFirstSibling();
            Image bg = UIFactory.Image("Bild", root, "menu", 0, 0, 1920, 900);
            bg.preserveAspect = false;
            var fit = bg.gameObject.AddComponent<AspectRatioFitter>();
            fit.aspectRatio = 1920f / 900f;
            fit.aspectMode = AspectRatioFitter.AspectMode.EnvelopeParent;
            petals = new RectTransform[GameManager.Ready && SeasonEventSystem.Current.effect == "schnee" ? 36 : 14];
            fall = new Vector3[petals.Length];
            bool snow = GameManager.Ready && SeasonEventSystem.Current.effect == "schnee";
            string[] kinds = snow ? new[] { "fx_flocke", "fx_schnee", "fx_flocke" } : new[] { "fx_bluete_rosa", "fx_bluete_weiss", "fx_bluete_rot" };
            for (int i = 0; i < petals.Length; i++)
            {
                petals[i] = UIFactory.Image("Blüte", root, kinds[i % 3], Random.Range(-1100f, 1100f), Random.Range(-600f, 600f), 34, 34).rectTransform;
                fall[i] = new Vector3(Random.Range(40f, 90f), Random.Range(0f, 9f), Random.Range(-60f, 60f));
            }
            // Bedienelemente bleiben im sicheren Bereich, das Bild füllt den ganzen Schirm.
            RectTransform safe = UIFactory.Stretch("Sicherer Bereich", root);
            safe.gameObject.AddComponent<SafeAreaHandler>();
            Image l = UIFactory.Image("Schriftzug", safe, "ui_logo", 470, -190, 860, 330);
            logo = UIFactory.Anchor(l.rectTransform, 0f, 1f);
            UIFactory.Text(logo, "Heikes\nMärchenhof", 0, -2, 560, 200, 76, TextAlignmentOptions.Center, true).color = UIFactory.Bad;
            bool running = GameManager.Ready && GameManager.Save.letterRead;
            Button play = UIFactory.Button(safe, "ui_btn_red", running ? "Weiter spielen" : "Spielen", 400, 380, 560, 150, () => SceneLoader.Load("FarmGameplay"), 58);
            UIFactory.Anchor((RectTransform)play.transform, 0f, 0f);
            CozyTween.Pop(play.transform, 0.5f, 0.7f);
            if (running)
            {
                Button letter = UIFactory.Button(safe, "ui_btn_wood", "Mein Brief", 262, 230, 284, 96, () => DedicationLetterUI.Instance.Show(null), 34, "icon_brief");
                UIFactory.Anchor((RectTransform)letter.transform, 0f, 0f);
            }
            Button set = UIFactory.Button(safe, "ui_btn_wood", "Einstellungen", running ? 578 : 400, 230, 320, 96, () => SettingsUI.Instance.Open(), 32, "icon_einstellungen");
            UIFactory.Anchor((RectTransform)set.transform, 0f, 0f);
            Image foot = UIFactory.Panel(safe, "ui_pill", 400, 96, 560, 62, false);
            UIFactory.Anchor(foot.rectTransform, 0f, 0f);
            UIFactory.Text(foot.transform, AudioManager.UsesOwnMusic(true) ? "Musik: Mit Liebe selbst gemacht" : "Mit Liebe für dich gemacht", 0, 2, 500, 46, 27);
            if (AudioManager.Instance != null) AudioManager.Instance.PlayMusic(true);
            if (GitHubUpdateChecker.Instance != null) GitHubUpdateChecker.Instance.Check(false);
        }

        private void Update()
        {
            if (logo == null) return;
            logo.localScale = Vector3.one * (1f + Mathf.Sin(Time.time * 1.4f) * 0.012f);
            for (int i = 0; i < petals.Length; i++)
            {
                Vector2 p = petals[i].anchoredPosition;
                p.y -= fall[i].x * Time.deltaTime;
                p.x += Mathf.Sin(Time.time + fall[i].y) * 30f * Time.deltaTime;
                if (p.y < -640f) p = new Vector2(Random.Range(-1100f, 1100f), 640f);
                petals[i].anchoredPosition = p;
                petals[i].Rotate(0f, 0f, fall[i].z * Time.deltaTime);
            }
        }
    }
}
