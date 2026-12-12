using System;
using System.Collections.Generic;
using System.Numerics;

public static class TestScore {
 public static void Check(int n){
  if (n<9 || n>22) throw new ArgumentOutOfRangeException();
  var terms=new List<ulong>[10];
  foreach (int k in new[]{3,4,6,7,8,9}) {
   terms[k]=new List<ulong>();
   for(int a=0;a<n;a++)
    for(int d=1;a+d*(k-1)<n;d++){
     ulong row=0;
     for (int i=0;i<k;i++) row|=1UL<<(a+i*d);
     terms[k].Add(row);
    }
  }
  long tested=0,with8=0,with7=0,apcount=0;
  bool Contains9(ulong S){
    foreach(ulong t in terms[9]) if ((t&S)==t) return true;
    return false;
  }
  int Count(ulong S, int k){
   int v=0;
   foreach(ulong t in terms[k]) if ((t&S)==t) v++;
   return v;
  }
  bool IsAP(ulong S) {
    int m=BitOperations.PopCount(S);
    if(m<3) return true;
    int a=BitOperations.TrailingZeroCount(S);
    int d=BitOperations.TrailingZeroCount(S&(S-1))-a;
    if(a+(m-1)*d>=n) return false;
    for(int i=2;i<m;i++) if((S&(1UL<<(a+i*d)))==0) return false;
    return true;
  }
  for(ulong S=1;S<1UL<<n;S++) {
   if(Contains9(S)) continue;
   int m=BitOperations.PopCount(S),a3=Count(S,3),a4=Count(S,4),a6=Count(S,6),a7=Count(S,7),a8=Count(S,8);
   int q=(m-1)*(m-2)/2-a3-a4-a6;
   int run=q+a8, q8=q+a7-a8;
   bool ap=IsAP(S);
   if(ap?(q8!=0||run!=(m==7?-1:0)):(run<=0||q8<=0)) throw new Exception("failure "+S);
   if(a8==0 && q!=run) throw new Exception();
   tested++; if(a8!=0) with8++; if(a7!=0 && a8==0) with7++; if(ap) apcount++;
  }
  Console.WriteLine("n="+n+" no9="+tested+" with8="+with8+" with7no8="+with7+" AP="+apcount);
 }
}
