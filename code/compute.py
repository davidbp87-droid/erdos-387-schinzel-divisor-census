import json, math, os
N=250000;K=20
def sieve(N):
    is_p=bytearray(b"\x01")*(N+1);is_p[0:2]=b"\x00\x00"
    for i in range(2,int(N**.5)+1):
        if is_p[i]:is_p[i*i:N+1:i]=b"\x00"*(((N-i*i)//i)+1)
    return [i for i in range(2,N+1) if is_p[i]]
def is_failure(n,k):
    C=math.comb(n,k)
    return all(C%d for d in range(n,n-k,-1)),C
def dmax(C,n):
    d=n
    while C%d:d-=1
    return d
def main():
    primes=sieve(N);fails=[];cand=0
    prev=2;gaps=[]
    for p in primes[1:]+[N+1]:
        if p-prev>2:gaps.append((prev,p))
        prev=p
    for a,b in gaps:
        for k in range(2,K+1):
            for n in range(max(a+k,2*k+1),min(b-1,N)+1):
                cand+=1
                bad,C=is_failure(n,k)
                if bad:fails.append((n,k,dmax(C,n)))
    for n in range(3,2*K+1):
        for k in range(2,min(K,n-1)+1):
            bad,C=is_failure(n,k)
            if bad:fails.append((n,k,dmax(C,n)))
    fails=sorted(set(fails))
    os.makedirs("data",exist_ok=True)
    with open("data/failures.csv","w") as f:
        f.write("n,k,d_max_le_n,ratio\n")
        for n,k,d in fails:f.write(f"{n},{k},{d},{d/n:.10f}\n")
    summary={"N":N,"K":K,"candidates_checked":cand,
      "failures":[{"n":n,"k":k,"d_max_le_n":d,"ratio":d/n} for n,k,d in fails]}
    with open("data/summary.json","w") as f:json.dump(summary,f,indent=2,sort_keys=True);f.write("\n")
    print("candidates",cand,"failures",fails)
if __name__=="__main__":main()
