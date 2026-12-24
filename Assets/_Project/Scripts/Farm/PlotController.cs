using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Zeigt ein Beet: Erde, Pflanzen in vier Wachstumsstufen und ein Funkeln, wenn alles reif ist.</summary>
    public class PlotController : FarmObject
    {
        private readonly List<SpriteRenderer> plants = new List<SpriteRenderer>();
        private SpriteRenderer ring;
        private int shownStage = -2;
        private string shownCrop = "";
        private bool shownWet;

        protected override void Build()
        {
            for (int i = 0; i < CropSystem.Cells(Data); i++)
            {
                SpriteRenderer r = NewSprite("Pflanze" + i, "", 0);
                if (Art.Wind != null) r.sharedMaterial = Art.Wind;
                plants.Add(r);
            }
        }

        protected override void Layout()
        {
            int w, h;
            BuildCatalog.Size(Def, Data.rotated, out w, out h);
            Vector2 center = transform.position;
            for (int i = 0; i < plants.Count; i++)
            {
                Vector2 p = IsoGrid.ToWorld(Data.gx + i % w, Data.gy + i / w);
                plants[i].transform.localPosition = p - center;
                plants[i].sortingOrder = IsoGrid.SortOrder(p.y);
            }
        }

        public override void Refresh()
        {
            base.Refresh();
            int stage = CropSystem.Stage(Data);
            shownWet = body.sprite != null && body.sprite.name.EndsWith("_wet");
            bool ripeNow = stage == 3 && shownStage != 3 && shownStage > -2;
            shownStage = stage;
            shownCrop = Data.crop;
            CropData c = GameDatabase.Crop(Data.crop);
            foreach (SpriteRenderer r in plants)
            {
                r.enabled = stage >= 0;
                if (stage < 0) continue;
                r.sprite = Art.Get("crop_" + Data.crop + "_" + stage);
                Material m = c != null && c.magic && stage == 3 ? Art.Shimmer : Art.Wind;
                if (m != null) r.sharedMaterial = m;
                r.color = Color.white;
                if (ripeNow) CozyTween.Pop(r.transform, 0.75f, 0.45f);
            }
        }

        protected override void Tick()
        {
            bool wet = Data.watered || TimeManager.Instance != null && TimeManager.Instance.Raining;
            if (CropSystem.Stage(Data) != shownStage || shownCrop != Data.crop || wet != shownWet) Refresh();
            if (shownStage == 3 && Random.value < 0.10f && ParticleEffectsManager.Instance != null)
                ParticleEffectsManager.Instance.Sparkle(transform.position + new Vector3(Random.Range(-0.3f, 0.3f), Random.Range(0.1f, 0.5f), 0f));
        }

        protected override string BubbleIcon() { return ""; }

        public void SetSelected(bool on)
        {
            if (ring == null && !on) return;
            if (ring == null) ring = NewSprite("Auswahl", "fx_feld_wahl", 0);
            ring.gameObject.SetActive(on);
            ring.sortingOrder = body.sortingOrder + 1;
            float k = Data.id == "plot_2x2" ? 2f : Data.id == "plot_1x2" ? 1.5f : 1f;
            ring.transform.localScale = new Vector3(k, k, 1f);
        }
    }
}
