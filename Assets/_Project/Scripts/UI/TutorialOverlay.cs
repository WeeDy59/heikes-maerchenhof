using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Pünktchen zeigt in den ersten Kapiteln, wo getippt oder gewischt wird. Ein Pfeil hüpft über dem Ziel.</summary>
    public class TutorialOverlay : MonoBehaviour
    {
        private RectTransform arrow, bubble;
        private TextMeshProUGUI text;
        private float tick;
        private bool toWorld;
        private Vector3 world;
        private Vector2 corner;
        private readonly HashSet<string> closed = new HashSet<string>();
        private string current = "";

        private void Start()
        {
            bubble = UIFactory.Rect("Sprechblase", transform, 0, 236, 960, 150);
            bubble.anchorMin = bubble.anchorMax = new Vector2(0.42f, 0f);
            UIFactory.Panel(bubble, "ui_card", 30, 0, 900, 142);
            UIFactory.Image("Pünktchen", bubble, "portrait_puenktchen_neugierig", -420, 16, 170, 180);
            text = UIFactory.Text(bubble, "", 20, 0, 690, 118, 30);
            UIFactory.Round(bubble, "wood", "icon_haken", 428, 0, 84, () => { closed.Add(current); Hide(); });
            Image pointer = UIFactory.Image("Pfeil", transform, "icon_pfeil_r", 0, 0, 120, 120);
            pointer.color = new Color(1f, 0.42f, 0.36f);
            arrow = pointer.rectTransform;
            arrow.localRotation = Quaternion.Euler(0f, 0f, -90f);
            arrow.SetAsFirstSibling();
            Hide();
        }

        private void Hide()
        {
            bubble.gameObject.SetActive(false);
            arrow.gameObject.SetActive(false);
        }

        private void Update()
        {
            if (!GameManager.Ready || bubble == null) return;
            tick -= Time.unscaledDeltaTime;
            if (tick <= 0f) { tick = 0.4f; Think(); }
            if (!arrow.gameObject.activeSelf) return;
            var parent = (RectTransform)transform;
            Rect r = parent.rect;
            Vector2 p;
            if (toWorld && FarmCameraController.Instance != null)
            {
                RectTransformUtility.ScreenPointToLocalPointInRectangle(parent, FarmCameraController.Instance.ToScreen(world), null, out p);
                p.x = Mathf.Clamp(p.x, r.xMin + 80, r.xMax - 80);
                p.y = Mathf.Clamp(p.y, r.yMin + 80, r.yMax - 120);
            }
            else p = new Vector2(corner.x < 0 ? r.xMax + corner.x : r.xMin + corner.x, corner.y < 0 ? r.yMax + corner.y : r.yMin + corner.y);
            arrow.anchoredPosition = p + new Vector2(0f, 96f + Mathf.Abs(Mathf.Sin(Time.unscaledTime * 4f)) * 34f);
        }

        private void Show(string id, string message, Vector3 where)
        {
            toWorld = true;
            world = where + new Vector3(0f, 0.4f, 0f);
            Show(id, message, true);
        }

        private void Show(string id, string message, Vector2 where)
        {
            toWorld = false;
            corner = where;
            Show(id, message, true);
        }

        private void Show(string id, string message, bool pointer)
        {
            bool fresh = id != current;
            current = id;
            text.text = message;
            arrow.gameObject.SetActive(pointer);
            bool on = !closed.Contains(id);
            if (on != bubble.gameObject.activeSelf || fresh && on) { bubble.gameObject.SetActive(on); if (on) CozyTween.Pop(bubble, 0.8f, 0.3f); }
        }

        private static readonly Vector2 ShopButton = new Vector2(-86, 88);
        private static readonly Vector2 BarnButton = new Vector2(-226, 74);

        private void Think()
        {
            SaveData s = GameManager.Save;
            QuestData q = QuestManager.Main;
            bool busy = UIWindow.AnyOpen || DialogueSystem.Busy || BuildMode.Instance != null && BuildMode.Instance.Active || RadialActionMenu.Instance != null && RadialActionMenu.Instance.Visible || HeikeController.Instance != null && HeikeController.Instance.Busy;
            if (s.chapter > 2 || q == null || busy || !s.letterRead) { Hide(); return; }
            for (int i = 0; i < q.goals.Count; i++)
            {
                if (QuestManager.Value(q, i) >= q.goals[i].amount) continue;
                if (Explain(q.goals[i])) return;
            }
            Hide();
        }

        private static PlacedObject Find(System.Predicate<PlacedObject> p)
        {
            int z = GameManager.Save.currentZone;
            return GameManager.Save.objects.Find(o => o.zone == z && p(o));
        }

        private bool Explain(GoalData g)
        {
            PlacedObject o;
            switch (g.type)
            {
                case "plant":
                    o = Find(CropSystem.IsEmpty);
                    if (o == null) { o = Find(CropSystem.IsRipe); if (o == null) return false; }
                    Show("plant", "Tippe auf ein freies Beet und wähle „Säen“. Mit dem Saatbeutel unten links kannst du auch einfach über mehrere Beete wischen!", FarmGridManager.WorldOf(o));
                    return true;
                case "water":
                    o = Find(x => CropSystem.IsGrowing(x) && !x.watered);
                    if (o == null) { o = Find(CropSystem.IsEmpty); if (o == null) return false; Show("water0", "Säe noch etwas aus, dann kannst du es gleich gießen.", FarmGridManager.WorldOf(o)); return true; }
                    Show("water", "Durst! Tippe auf die Pflanze und dann auf „Gießen“. Gegossenes wächst ein ganzes Stück schneller.", FarmGridManager.WorldOf(o));
                    return true;
                case "harvest":
                    o = Find(x => CropSystem.IsRipe(x) && (g.target.Length == 0 || x.crop == g.target));
                    if (o != null) { Show("harvest", "Reif! Tippe auf das Beet, dann erntet Heike. Oder leg den Finger auf ein reifes Beet und wisch über die anderen.", FarmGridManager.WorldOf(o)); return true; }
                    if (Find(x => x.crop == g.target) != null) return false;
                    o = Find(CropSystem.IsEmpty);
                    if (o == null) return false;
                    Show("harvest_" + g.target, "Tippe auf ein freies Beet, dann auf „Auswählen“, und such dir " + GameDatabase.ItemName(g.target, 2) + " aus.", FarmGridManager.WorldOf(o));
                    return true;
                case "clear":
                    o = Find(x => x.id.StartsWith("obst_") && !ForageSystem.IsFind(x));
                    if (o == null) return false;
                    Show("clear", "Tippe auf Unkraut, Steine oder Stümpfe, um Platz zu schaffen. Manchmal liegt etwas darunter!", FarmGridManager.WorldOf(o));
                    return true;
                case "repair":
                    o = Find(x => x.id == "brunnen");
                    if (g.target != "brunnen" || o == null) return false;
                    Show("repair", "Tippe auf den alten Brunnen. Danach passt doppelt so viel Wasser in deine Gießkanne.", FarmGridManager.WorldOf(o));
                    return true;
                case "build":
                    Show("build_" + g.target, "Tippe auf den Hofladen und such dir aus: " + (g.target == "deko" ? "etwas Hübsches unter „Schmuck“" : BuildCatalog.Get(g.target).Name) + ". Zieh es an deinen Lieblingsplatz und tippe auf den grünen Haken.", ShopButton);
                    return true;
                case "sell":
                    Show("sell", "In der Scheune kannst du deine Ernte am Markt verkaufen. Achte auf das Schild „Heute besonders gefragt!“.", BarnButton);
                    return true;
                case "craft":
                    o = Find(x => x.id == "muehle");
                    if (o == null) return false;
                    Show("craft", "Tippe auf die Windmühle. Aus Getreide mahlt sie Mehl und leckeres Tierfutter.", FarmGridManager.WorldOf(o));
                    return true;
                case "feed": case "collect":
                    o = Find(x => x.id.StartsWith("stall_"));
                    if (o == null) return false;
                    Show("feed", "Tippe auf den Stall: füttern, streicheln und später einsammeln, was dir die Tiere schenken.", FarmGridManager.WorldOf(o));
                    return true;
                case "order":
                    Show("order", "Vor deinem Stand wartet Kundschaft! Tippe auf den Knopf mit dem Handschlag und schau, was gewünscht wird.", new Vector2(-350, 74));
                    return true;
                default: return false;
            }
        }
    }
}
