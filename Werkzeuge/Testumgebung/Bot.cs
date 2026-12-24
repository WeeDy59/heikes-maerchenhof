using System; using System.Collections.Generic; using System.Linq; using UnityEngine; using HeikesMaerchenhof;
static class Bot{
 static SaveData S=>GameManager.Save; static long active; static HashSet<string> keep=new(); static Dictionary<string,int> want=new();
 static bool Has(string id)=>S.objects.Exists(o=>o.id==id);
 static bool Build(string id){var d=BuildCatalog.Get(id);if(d==null){Debug.LogError("Bau unbekannt "+id);return false;}if(FarmGridManager.WhyNot(d).Length>0)return false;int x,y;foreach(var z in S.zones.Where(z=>z.open).OrderBy(z=>z.freeParcels.Count>3?0:1))if(FarmGridManager.FindSpot(d,z.id,new Vector2(0,-2),out x,out y)){S.currentZone=z.id;if(FarmGridManager.Place(d,z.id,x,y,false)!=null)return true;}
  Land();return false;}
 static bool Land(){foreach(var z in S.zones.Where(z=>z.open).OrderBy(z=>ZoneManager.ParcelCost(z.id)))for(int p=0;p<12;p++)if(ZoneManager.ClearParcel(z.id,p))return true;return false;}
 static void Need(string it,int n,int depth=0){ if(depth>6)return; int have=InventoryManager.Count(it); keep.Add(it); if(have>=n)return; Produce(it,n-have,depth);}
 static void Produce(string it,int n,int depth){ keep.Add(it);
  var c=GameDatabase.Crop(it);if(c!=null){want[it]=Math.Max(want.GetValueOrDefault(it),n);return;}
  foreach(var t in GameDatabase.Trees.trees)if(t.fruit==it){if(!Has("baum_"+t.id))Build("baum_"+t.id);return;}
  foreach(var a in GameDatabase.Animals.animals)if(a.product==it){if(!Has("stall_"+a.id))Build("stall_"+a.id);else foreach(var o in S.objects.Where(o=>o.id=="stall_"+a.id&&AnimalStable.IsHungry(o)).ToArray()){Need(a.feed,AnimalStable.FeedNeeded(o),depth+1);AnimalStable.Feed(o);}return;}
  var r=GameDatabase.Recipe(it);if(r!=null){if(!Has(r.workshop)){Build(r.workshop);return;}var o=S.objects.First(x=>x.id==r.workshop);int per=Math.Max(1,r.amount);for(int i=0;i<Math.Min(3,(n+per-1)/per);i++){foreach(var g in r.ingredients)Need(g.item,g.amount*(i+1),depth+1);if(WorkshopSystem.HasIngredients(r))WorkshopSystem.Start(o,r);}return;}
  if(it!="hofmist"&&it!="feenduenger"&&it!="zaubergiesskanne")Debug.LogError("Nicht herstellbar: "+it);}
 static void Sell(int until){foreach(var i in InventoryManager.List("alles","","preis").ToArray()){if(S.taler>=until)return;var d=GameDatabase.Item(i.id);if(d.category=="besonderes"||d.category=="futter"||i.id=="goldene_erdbeere")continue;int spare=i.count-(keep.Contains(i.id)?12:3);if(spare>0)MarketSimulator.Sell(i.id,spare);}}
 static void Goal(GoalData g,int left){string t=g.target??"";switch(g.type){
  case "plant":case "harvest":if(t!="")want[t]=Math.Max(want.GetValueOrDefault(t),left);break;
  case "clear":foreach(var o in S.objects.Where(o=>o.id.StartsWith("obst_")).Take(3).ToArray())FarmGridManager.Clear(o);break;
  case "build":if(t=="deko")Build("deko_"+GameDatabase.Decorations.decorations.Where(d=>d.level<=S.level&&d.stars==0).OrderBy(d=>d.cost).First().id);else Build(t);break;
  case "repair":ZoneManager.Repair(t);break;case "zone":ZoneManager.OpenZone(g.amount);break;case "land":Land();break;
  case "craft":if(t!="")Produce(t,left,0);else Produce("futter_koerner",left,0);break;case "collect":if(t!="")Produce(t,left,0);break;
  case "feed":if(t!=""&&!Has("stall_"+t))Build("stall_"+t);break;
  case "upgrade":{var o=S.objects.Find(x=>x.id==t);if(o!=null)UpgradeSystem.Buy(o);break;}
  case "sell":foreach(var i in InventoryManager.List("alles","","preis").ToArray())if(GameDatabase.Item(i.id).category=="feld"&&i.count>2)MarketSimulator.Sell(i.id,Math.Min(i.count-2,left));break;
  case "charme":{var b=GameDatabase.Decorations.decorations.Where(d=>d.level<=S.level&&d.stars==0&&d.cost<=S.taler).OrderByDescending(d=>d.charm/(float)Math.Max(1,d.cost)).FirstOrDefault();if(b!=null)Build("deko_"+b.id);break;}}}
 static void Step(){ foreach(var o in S.objects.ToArray()){if(CropSystem.IsRipe(o))CropSystem.Harvest(o);else if(o.id.StartsWith("baum_")&&TreeSystem.IsRipe(o))TreeSystem.Harvest(o);else if(o.id.StartsWith("stall_")){if(AnimalStable.IsReady(o))AnimalStable.Collect(o);AnimalStable.Pet(o);}else if(WorkshopSystem.ReadyCount(o)>0)WorkshopSystem.Collect(o);}
  want.Clear();keep.Clear();var q=QuestManager.Main;if(q!=null&&S.quest.id==q.id)for(int i=0;i<q.goals.Count;i++){int l=q.goals[i].amount-QuestManager.Value(q,i);if(l>0)Goal(q.goals[i],l);}
  if(S.level>=2&&S.chapter>1||S.chapter>2){foreach(var o in S.objects.Where(o=>o.id.StartsWith("stall_")&&AnimalStable.IsHungry(o)).ToArray()){var a=AnimalStable.Kind(o);Need(a.feed,AnimalStable.FeedNeeded(o)+2,2);AnimalStable.Feed(o);}
   foreach(var o in S.objects.Where(o=>GameDatabase.Workshop(o.id)!=null).ToArray())foreach(var r in WorkshopSystem.Recipes(o.id).Where(r=>r.level<=S.level).OrderByDescending(r=>r.level).Take(3))if(QuestManager.Producible(r.id)&&InventoryManager.Count(r.id)<4)Need(r.id,4,3);}
  foreach(var o in S.orders.ToArray())if(CustomerOrderSystem.CanServe(o))CustomerOrderSystem.Serve(o);else foreach(var w in o.wishes)if(GameDatabase.Crop(w.id)!=null)want[w.id]=Math.Max(want.GetValueOrDefault(w.id),w.count);
  foreach(var x in S.sideQuests.ToArray()){if(x.finished)QuestManager.ClaimSide(x);else Goal(x.goal,x.goal.amount-x.progress);} foreach(var d in S.daily.ToArray())if(!d.claimed&&d.progress>=d.goal.amount)QuestManager.ClaimDaily(d);foreach(var a in GameDatabase.Achievements.achievements)while(AchievementSystem.CanClaim(a))AchievementSystem.Claim(a);if(DailyRewardSystem.Available)DailyRewardSystem.Claim();
  foreach(var f in GameDatabase.Friends.friends){if(FriendshipSystem.EpisodeReady(f.id))FriendshipSystem.PlayEpisode(f.id,null);if(FriendshipSystem.CanGift(f.id)){var g=f.gifts.FirstOrDefault(i=>InventoryManager.Count(i)>1);if(g!=null)FriendshipSystem.Gift(f.id,g);}}
  int plots=S.objects.Count(CropSystem.IsPlot);if(plots<Math.Min(26,5+S.level)&&S.taler>60)Build("plot_1x1");
  var e=S.objects.Where(CropSystem.IsEmpty).ToList();var wl=want.OrderBy(k=>GameDatabase.Crop(k.Key).seconds).ToList();int k=0;
  foreach(var p in e){string id=null;for(int t=0;t<wl.Count;t++){var w=wl[(k+t)%wl.Count];var c=GameDatabase.Crop(w.Key);if(CropSystem.IsUnlocked(c)&&S.objects.Count(o=>o.crop==w.Key)*Math.Max(1,c.yieldAmount)<w.Value+2&&c.seedCost<=S.taler){id=w.Key;k+=t+1;break;}}
   if(id==null)id=GameDatabase.Crops.crops.Where(c=>!c.storyOnly&&c.level<=S.level&&c.seedCost<=S.taler&&c.seconds<=900).OrderByDescending(c=>c.level).Select(c=>c.id).FirstOrDefault()??"walderdbeere";CropSystem.Sow(p,id);}
  CropSystem.RefillTank();foreach(var p in S.objects.ToArray())if(CropSystem.IsGrowing(p)&&!p.watered)CropSystem.Water(p);
  int goal=200+S.level*S.level*12;if(q!=null)foreach(var g in q.goals){if(g.type=="build"&&g.target!="deko")goal=Math.Max(goal,BuildCatalog.Get(g.target).Cost+100);if(g.type=="repair")goal=Math.Max(goal,GameDatabase.Repair(g.target).cost+100);if(g.type=="zone")goal=Math.Max(goal,GameDatabase.Zone(g.amount).cost+100);if(g.type=="upgrade")goal=Math.Max(goal,(UpgradeSystem.Next(S.objects.Find(x=>x.id==g.target))?.Cost??0)+100);}
  Sell(goal);if(S.taler>goal*2&&Prog_rnd()%9==0){var d=GameDatabase.Trees.trees.Where(t=>t.level<=S.level&&!Has("baum_"+t.id)).FirstOrDefault();if(d!=null)Build("baum_"+d.id);else{var a=GameDatabase.Animals.animals.Where(t=>t.level<=S.level&&!Has("stall_"+t.id)).FirstOrDefault();if(a!=null)Build("stall_"+a.id);}}
  Prog.F(1);for(int i=0;i<12;i++){if(!DialogueSystem.Busy)StoryManager.Advance();if(!DialogueSystem.Busy)break;Prog.Talk();} UIWindow.CloseAll(); }
 static int rn;static int Prog_rnd()=>rn=(rn*1103515245+12345)&0x7fffffff;
 public static void Run(int maxSteps){ UnityEngine.SceneManagement.SceneManager.cur="FarmGameplay";GameManager.EnsureSave();S.letterRead=true;Prog.Load("FarmGameplay");Prog.F(3);var sw=System.Diagnostics.Stopwatch.StartNew(); int ch=0,qi=-9,stuck=0,min=0;long t0=GameTime.Now;
  for(int n=0;n<maxSteps&&sw.Elapsed.TotalSeconds<85;n++){ Step(); if(S.chapter!=ch){ch=S.chapter;Console.WriteLine($"Kapitel {ch}: Stufe {S.level} Taler {S.taler} Sterne {S.stars} aktiv {min/60f:0.0} h Schritt {n}  Beete {S.objects.Count(CropSystem.IsPlot)} Objekte {S.objects.Count} Land {ZoneManager.ClearedParcels} Charme {DecorationSystem.Charm}");}
   if(S.questIndex!=qi){qi=S.questIndex;stuck=0;}else if(++stuck==400){var q=QuestManager.Main;Console.WriteLine($"HAENGT Kap {S.chapter} Q {qi} Stufe {S.level} Taler {S.taler}: "+(q==null?"wartet auf Level":q.title+" | "+string.Join(", ",q.goals.Select((g,i)=>$"{g.type} {g.target} {QuestManager.Value(q,i)}/{g.amount}"))));}
   if(S.chapter>20)break; GameTime.TestOffset+=120;min+=2; if(min%120==0){GameTime.TestOffset+=36000;} }
  Console.WriteLine($"Ende: Kapitel {S.chapter} Aufgabe {S.questIndex} Stufe {S.level} aktiv {min/60f:0.0} h, Tage {(GameTime.Now-t0)/86400f:0.0}, Tagebuch {S.diaryPages}, Freunde {string.Join(",",S.friends.Select(f=>f.id+":"+f.hearts+"/"+f.episodes))}, {sw.Elapsed.TotalSeconds:0}s"); }
}
