using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Die Windmühle: eine Werkstube, deren Flügel sich drehen – schneller, wenn gemahlen wird.</summary>
    public class MillSystem : WorkshopSystem
    {
        private SpriteRenderer blades;
        private float angle;

        protected override void Build()
        {
            blades = NewSprite("Flügel", "bld_blades_0", 0);
            blades.transform.localPosition = new Vector3(-0.622f, 1.30f, 0f);
        }

        protected override void Layout() { blades.sortingOrder = Order + 2; }

        protected override void Animate(float dt)
        {
            base.Animate(dt);
            angle += dt * (Working ? 9f : 2.2f);
            // Vier gleiche Flügel, daher wiederholt sich das Bild nach 90 Grad (6 Bilder zu je 15 Grad).
            blades.sprite = Art.Get("bld_blades_" + Mathf.FloorToInt(Mathf.Repeat(angle, 6f)));
        }
    }
}
