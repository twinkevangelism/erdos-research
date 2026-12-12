import problem151.Coupling

/-! A triangle core, together with all its lone exterior edges. -/
namespace Erdos151
open Finset SimpleGraph
open scoped Classical
noncomputable section
variable {n : ℕ} {G : SimpleGraph (Fin n)} {J S A C : Finset (Fin n)}

/-- The canonical choice is the union of the triangles. -/
def triangleCore (G : SimpleGraph (Fin n)) : Finset (Fin n) :=
  univ.filter fun x => ∃ y z, G.Adj x y ∧ G.Adj x z ∧ G.Adj y z

def CoversTriangles (G : SimpleGraph (Fin n)) (J : Finset (Fin n)) : Prop :=
  triangleCore G ⊆ J

theorem CoversTriangles.mem (h : CoversTriangles G J) {x y z : Fin n}
    (xy : G.Adj x y) (xz : G.Adj x z) (yz : G.Adj y z) : x ∈ J :=
  h (mem_filter.mpr ⟨mem_univ _, y, z, xy, xz, yz⟩)

/-- Includes both mixed-triangle exclusions and triangle-freeness of the exterior. -/
theorem CoversTriangles.lone (h : CoversTriangles G J) {x y : Fin n}
    (hx : x ∉ J) (xy : G.Adj x y) : G.IsBigMaximalClique {x,y} := by
  refine ⟨⟨?_, ?_⟩, (card_pair xy.ne).ge⟩
  · change G.IsClique (↑({x,y} : Finset (Fin n)) : Set (Fin n))
    rw [coe_insert, coe_singleton, isClique_pair]
    exact fun _ => xy
  · intro D hd sub z hz
    by_contra hn
    have zx : z ≠ x := ne_of_mem_of_not_mem (mem_insert_self x {y}) hn |>.symm
    have zy : z ≠ y := ne_of_mem_of_not_mem (by simp : y ∈ ({x,y} : Finset _)) hn |>.symm
    exact hx (h.mem xy (hd (sub (by simp)) hz zx.symm) (hd (sub (by simp)) hz zy.symm))

/-- Maximality relative to J, with its original vertex labels. -/
def BigIn (G : SimpleGraph (Fin n)) (J C : Finset (Fin n)) : Prop :=
  C ⊆ J ∧ G.IsClique (C : Set (Fin n)) ∧ 2 ≤ C.card ∧
  ∀ D : Finset (Fin n), D ⊆ J → G.IsClique (D : Set (Fin n)) → C ⊆ D → D ⊆ C

def FreeIn (G : SimpleGraph (Fin n)) (J S : Finset (Fin n)) : Prop :=
  ∀ ⦃C⦄, BigIn G J C → ¬ C ⊆ S

theorem CoversTriangles.bigIn_iff (h : CoversTriangles G J) :
    BigIn G J C ↔ C ⊆ J ∧ G.IsBigMaximalClique C := by
  constructor
  · rintro ⟨sub, hc, size, maximal⟩
    refine ⟨sub, ⟨hc, ?_⟩, size⟩
    intro D hd cd
    apply maximal D _ hd cd
    intro x hx
    by_contra hn
    obtain ⟨y,hy,z,hz,yz⟩ := one_lt_card.mp size
    exact hn (h.mem (hd hx (cd hy) (ne_of_mem_of_not_mem (sub hy) hn).symm)
      (hd hx (cd hz) (ne_of_mem_of_not_mem (sub hz) hn).symm) (hc hy hz yz))
  · rintro ⟨sub,hc⟩
    exact ⟨sub,hc.1.1,hc.2,fun _ _ hd cd => hc.1.le_of_ge hd cd⟩

/-- Exterior after removing the union of the neighborhoods of S. -/
def available (G : SimpleGraph (Fin n)) (J S : Finset (Fin n)) : Finset (Fin n) :=
  Jᶜ.filter fun v => ∀ x ∈ S, ¬ G.Adj v x

def alphaOn (G : SimpleGraph (Fin n)) (A : Finset (Fin n)) : ℕ :=
  subsetMax A (fun X => G.IsIndepSet (X : Set (Fin n))) card

theorem CoversTriangles.split (h : CoversTriangles G J) (hs : S ⊆ J) (ha : A ⊆ Jᶜ) :
    IsFree G (S ∪ A) ↔ FreeIn G J S ∧ A ⊆ available G J S ∧
      G.IsIndepSet (A : Set (Fin n)) := by
  constructor
  · intro hf
    have lone : ∀ x ∈ A, ∀ y ∈ S ∪ A, ¬ G.Adj x y := by
      intro x hx y hy xy
      exact hf (h.lone (mem_compl.mp (ha hx)) xy)
        (insert_subset (mem_union_right _ hx) (singleton_subset_iff.mpr hy))
    exact ⟨fun _ hc sub => hf (h.bigIn_iff.mp hc).2 (sub.trans subset_union_left),
      fun x hx => mem_filter.mpr ⟨ha hx,fun y hy => lone x hx y (mem_union_left _ hy)⟩,
      fun x hx y hy _ => lone x hx y (mem_union_right _ hy)⟩
  · rintro ⟨hf, av, ind⟩ C hc sub
    apply hf (h.bigIn_iff.mpr ⟨?_,hc⟩)
    all_goals
      intro x hx
      rcases mem_union.mp (sub hx) with xs | xa
      · first | exact xs | exact hs xs
      obtain ⟨y,hy,yx⟩ := exists_mem_ne hc.2 x
      have xy := hc.1.1 hx hy yx.symm
      rcases mem_union.mp (sub hy) with ys | ya
      · exact ((mem_filter.mp (av xa)).2 y ys xy).elim
      · exact (ind xa ya yx.symm xy).elim

theorem CoversTriangles.score_le (h : CoversTriangles G J) (hs : S ⊆ J)
    (hf : FreeIn G J S) : S.card + alphaOn G (available G J S) ≤ beta G := by
  have aux : ∀ A ⊆ available G J S, G.IsIndepSet (A : Set (Fin n)) →
      S.card + A.card ≤ beta G := by
    intro A av ind
    have ha : A ⊆ Jᶜ := fun _ hx => (mem_filter.mp (av hx)).1
    have hd : Disjoint S A := disjoint_left.mpr fun _ hx hy => mem_compl.mp (ha hy) (hs hx)
    rw [← card_union_of_disjoint hd]
    exact ((h.split hs ha).mpr ⟨hf,av,ind⟩).card_le_beta
  have h0 := aux ∅ (empty_subset _) (by simp [SimpleGraph.IsIndepSet])
  have h1 : alphaOn G (available G J S) ≤ beta G - S.card :=
    subsetMax_le fun A av ind => by have := aux A av ind; omega
  simp only [card_empty] at h0
  omega

theorem triangle_free_exterior (h : CoversTriangles G J) :
    beta G = subsetMax J (FreeIn G J) (fun S => S.card + alphaOn G (available G J S)) := by
  apply le_antisymm
  · apply subsetMax_le
    intro U _ hu
    have hs : U ∩ J ⊆ J := inter_subset_right
    have ha : U \ J ⊆ Jᶜ := fun _ hx => mem_compl.mpr (mem_sdiff.mp hx).2
    have he : U ∩ J ∪ (U \ J) = U := by ext; simp; tauto
    obtain ⟨hf,av,ind⟩ := (h.split hs ha).mp (he.symm ▸ hu : IsFree G (U ∩ J ∪ (U \ J)))
    apply le_trans _ (le_subsetMax _ hs hf)
    change U.card ≤ (U ∩ J).card + alphaOn G (available G J (U ∩ J))
    have hα : (U \ J).card ≤ alphaOn G (available G J (U ∩ J)) := le_subsetMax card av ind
    have := card_sdiff_add_card_inter U J
    omega
  · exact subsetMax_le fun _ hs hf => h.score_le hs hf

theorem CoversTriangles.alpha_le_beta (h : CoversTriangles G J) :
    alphaOn G Jᶜ ≤ beta G := by
  have hf : FreeIn G J ∅ := by
    intro C hc sub
    have := card_le_card sub
    have := hc.2.2.1
    simp only [card_empty] at *
    omega
  simpa [available] using h.score_le (empty_subset _) hf

theorem canonical_exterior (G : SimpleGraph (Fin n)) :
    beta G = subsetMax (triangleCore G) (FreeIn G (triangleCore G))
      (fun S => S.card + alphaOn G (available G (triangleCore G) S)) :=
  triangle_free_exterior (show CoversTriangles G (triangleCore G) from Subset.rfl)

theorem CoversTriangles.attachment_independent (h : CoversTriangles G J) (x : Fin n) :
    G.IsIndepSet {y | y ∉ J ∧ G.Adj x y} := by
  intro y hy z hz _ yz
  exact hy.1 (h.mem hy.2.symm yz hz.2)

theorem CoversTriangles.no_shared_exterior (h : CoversTriangles G J)
    {x y z : Fin n} (xy : G.Adj x y) (hz : z ∉ J) (xz : G.Adj x z) : ¬ G.Adj y z :=
  fun yz => hz (h.mem xz.symm yz.symm xy)

end
end Erdos151
