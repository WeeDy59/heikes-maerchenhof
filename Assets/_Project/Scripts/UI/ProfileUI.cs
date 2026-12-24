using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Heikes Profil mit Garderobe (Strohhut) und kleiner Hofchronik.</summary>
    public class ProfileUI : UIWindow
    {
        public static ProfileUI Instance { get; private set; }
        protected override string Title { get { return "Heike"; } }
        protected override Vector2 Size { get { return new Vector2(1440, 860); } }
        private RectTransform body;

        protected override void Awake() { Instance = this; }
        protected override void Build() { body = UIFactory.Rect("Inhalt", frame, 0, -20, 10, 10); }

        public override void Refresh()
        {
            SaveData s = GameManager.Save;
            UIFactory.Clear(body);
            UIFactory.Panel(body, "ui_card", -430, 0, 500, 720, false);
            UIFactory.Image("Heike", body, HeikeVisualBuilder.Portrait("froehlich"), -430, 110, 420, 460);
            UIFactory.Text(body, LevelSystem.Title, -430, -150, 450, 50, 33, TextAlignmentOptions.Center, true);
            UIFactory.Text(body, "Strohhut", -510, -250, 220, 60, 32, TextAlignmentOptions.Center, true);
            UIFactory.Switch(body, -330, -250, s.strawHat, on => { s.strawHat = on; GameManager.SaveSoon(); AudioManager.Play("glitzer"); Refresh(); });
            Row("icon_ep", "Level", s.level.ToString(), 0);
            Row("icon_charme", "Hof-Charme", UIFactory.Number(DecorationSystem.Charm) + " (" + DecorationSystem.EpPerHour + " EP pro Stunde)", 1);
            Row("icon_ernte", "Feldfrüchte geerntet", UIFactory.Number(GameManager.Counter("harvest")), 2);
            Row("icon_wasser", "Pflanzen gegossen", UIFactory.Number(GameManager.Counter("water")), 3);
            Row("icon_herz", "Tiere gestreichelt", UIFactory.Number(GameManager.Counter("pet")), 4);
            Row("bld_stand", "Kunden glücklich gemacht", UIFactory.Number(GameManager.Counter("order")), 5);
            Row("wild_1", "Wildnis freigelegt", UIFactory.Number(ZoneManager.ClearedParcels), 6);
            Row("icon_uhr", "Auf dem Hof seit", System.DateTimeOffset.FromUnixTimeSeconds(s.created).LocalDateTime.ToString("dd.MM.yyyy"), 7);
        }

        private void Row(string icon, string name, string value, int i)
        {
            Image c = UIFactory.Panel(body, "ui_card", 270, 318 - i * 91, 840, 84, false);
            UIFactory.Image("Bild", c.transform, icon, -372, 0, 62, 62);
            UIFactory.Text(c.transform, name, -120, 0, 400, 50, 28, TextAlignmentOptions.Left);
            UIFactory.Text(c.transform, value, 240, 0, 320, 50, 29, TextAlignmentOptions.Right, true);
        }
    }
}
