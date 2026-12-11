module

public import QS.Lib.CertSeriesWitness

/-! Literal encoding for charts with large coefficient alphabets. Every code is
stored in full. The proof compares the unpacked code with the kernel computation. -/

@[expose] public section
namespace QS.Cert.Place.SeriesWideWitness
open SeriesWitness (Block Packed encodeInt decodeInt)

def packBlock (p : CPoly) : Block := Id.run do
  let k := 1 + p.foldl (fun a t => max a t.2.log2) 0
  let w := 1 + p.foldl (fun a t => max a (encodeInt t.1).log2) 0
  let n := p.foldr (fun t b => ((b <<< k ||| t.2) <<< w) ||| encodeInt t.1) 0
  let tag := ((n % 18446744073709551557) ||| 1)
  return (p.length,k,w,(n <<< 64) ||| tag)

def pack (w : Window) : Packed :=
  (w.cut,w.terms.map fun (i,p) =>
    (i,p.den,(List.range ((p.num.length+15)/16)).map fun j => packBlock ((p.num.drop (16*j)).take 16)))

def unpackBlock (b : Block) : CPoly :=
  let k := b.2.1
  let w := b.2.2.1
  let rec go (n data : ℕ) : CPoly := match n with
    | 0 => []
    | n+1 =>
      let c := decodeInt (data &&& (2^w-1))
      let m := (data >>> w) &&& (2^k-1)
      (c,m) :: go n (data >>> (k+w))
  go b.1 (b.2.2.2 >>> 64)

def unpack (w : Packed) : Window :=
  ⟨w.2.map (fun (i,d,blocks) => (i,⟨blocks.flatMap unpackBlock,d⟩)),w.1⟩

end QS.Cert.Place.SeriesWideWitness
