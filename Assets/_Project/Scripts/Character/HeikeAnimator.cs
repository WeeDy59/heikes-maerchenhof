using UnityEngine;

namespace HeikesMaerchenhof
{
    public enum HeikePose { Idle, Walk, Sow, Water, Harvest, Pet, Joy }

    /// <summary>Bildfolgen für Heike: Stehen mit wippendem Rock, Laufen, Säen, Gießen, Ernten, Streicheln, Jubeln.</summary>
    public class HeikeAnimator : MonoBehaviour
    {
        public SpriteRenderer Body;
        public HeikePose Pose { get; private set; }
        public bool Back { get; set; }
        /// <summary>Blickrichtung. Von vorn ist Heike nach links schauend gemalt, von hinten nach rechts.</summary>
        public bool FaceRight { get; set; }
        public float WalkSpeed = 1f;

        private float time;

        public void Set(HeikePose pose)
        {
            if (Pose == pose) return;
            Pose = pose;
            time = 0f;
        }

        private void Update()
        {
            if (Body == null) return;
            time += Time.deltaTime;
            string key;
            switch (Pose)
            {
                case HeikePose.Walk: key = (Back ? "r_walk_" : "walk_") + Mathf.FloorToInt(time * 10f * WalkSpeed) % 6; break;
                case HeikePose.Sow: key = "saeen_" + Mathf.FloorToInt(time * 5f) % 2; break;
                case HeikePose.Water: key = "giessen_" + Mathf.FloorToInt(time * 4f) % 2; break;
                case HeikePose.Harvest: key = "ernten_" + Mathf.FloorToInt(time * 5f) % 2; break;
                case HeikePose.Pet: key = "streicheln_" + Mathf.FloorToInt(time * 3f) % 2; break;
                case HeikePose.Joy: key = "jubel_" + Mathf.FloorToInt(time * 4f) % 2; break;
                default:
                    // Atmen und Rockschwung, dazwischen ein Blinzeln
                    float t = Mathf.Repeat(time, 4.2f);
                    key = Back ? "r_idle_0" : t > 4.05f ? "idle_1" : Mathf.Repeat(t, 1.6f) < 0.8f ? "idle_0" : "idle_2";
                    break;
            }
            Body.sprite = Art.Get(HeikeVisualBuilder.Key(key));
            Body.flipX = Back ? !FaceRight : FaceRight;
            float hop = Pose == HeikePose.Joy ? Mathf.Abs(Mathf.Sin(time * 6f)) * 0.28f : 0f;
            Body.transform.localPosition = new Vector3(0f, hop, 0f);
            Body.sortingOrder = IsoGrid.SortOrder(transform.position.y) + 5;
        }
    }
}
