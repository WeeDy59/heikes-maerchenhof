using System;
using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Wiederverwendung von Sprites, Partikeln und Symbolen – für ruhige 60 Bilder pro Sekunde.</summary>
    public class ObjectPool<T> where T : Component
    {
        private readonly Stack<T> free = new Stack<T>();
        private readonly Func<T> create;

        public ObjectPool(Func<T> create, int prewarm = 0)
        {
            this.create = create;
            for (int i = 0; i < prewarm; i++) Return(create());
        }

        public T Get()
        {
            while (free.Count > 0)
            {
                T item = free.Pop();
                if (item == null) continue;
                item.gameObject.SetActive(true);
                return item;
            }
            return create();
        }

        public void Return(T item)
        {
            if (item == null) return;
            item.gameObject.SetActive(false);
            free.Push(item);
        }
    }
}
