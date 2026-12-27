import json, math
# Independent second implementation: prime-exponent caps (Kummer), no prime-gap filter.
def spf_sieve(N):
    spf=list(range(N+1))
    for i in range(2,int(N**.5)+1):
        if spf[i]==i:
            for j in range(i*i,N+1,i):
                if spf[j]==j:spf[j]=i
    return spf
def fac(x,spf):
    r=[]
    while x>1:
        p=spf[x];e=0
        while x%p==0:x//=p;e+=1
        r.append((p,e))
    return r
def vpC(n,k,p):
    a,b,c,carry=k,n-k,0,0
    while a or b:
        if a%p+b%p+carry>=p:c+=1;carry=1
        else:carry=0
        a//=p;b//=p
    return c
def failure_caps(n,k,facs):
    return all(any(vpC(n,k,p)<e for p,e in facs[d]) for d in range(n,n-k,-1))
def main():
    summary=json.load(open("data/summary.json"))
    fails=[(x["n"],x["k"],x["d_max_le_n"]) for x in summary["failures"]]
    assert fails==[(99215,15,97019),(249695,15,224141)],fails
    # brute force subset, independent of prime-gap argument
    M=10000;spf=spf_sieve(M);facs=[[]]+[fac(i,spf) for i in range(1,M+1)]
    brute=[(n,k) for n in range(3,M+1) for k in range(2,min(20,n-1)+1) if failure_caps(n,k,facs)]
    assert brute==[],brute[:5]
    # direct exact re-check of both failures and maximality of d
    for n,k,d in fails:
        C=math.comb(n,k)
        assert C%d==0
        assert all(C%x for x in range(d+1,n+1))
    # negative controls must be rejected
    assert not failure_caps(100,15,facs)
    n,k,d=fails[1];C=math.comb(n,k)
    assert C%(d+1)!=0  # mutated d_max is not a divisor / not maximal claim fails
    assert any(math.comb(99215,20)%x==0 for x in range(99215-19,99216))  # k=20 window is not a failure
    print("verify387 OK (caps brute force n<=10000 empty; failures rechecked; negative controls rejected)")
if __name__=="__main__":main()
