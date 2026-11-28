#include <bits/stdc++.h>
using namespace std;
int edge(int i,int j,int x,int y){return max(i+j, abs(x+y))+max(j-i,abs(x-y));}  // i<j
int val(vector<int> const &t){int n=t.size(),s=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)s+=edge(i,j,t[i],t[j]);return s;}
int swapped(vector<int> const &t,int i,int j){int n=t.size();int d=0;for(int k=0;k<n;k++)if(k!=i&&k!=j){d+=edge(min(i,k),max(i,k),i<k?t[j]:t[k],i<k?t[k]:t[j])-edge(min(i,k),max(i,k),i<k?t[i]:t[k],i<k?t[k]:t[i]);d+=edge(min(j,k),max(j,k),j<k?t[i]:t[k],j<k?t[k]:t[i])-edge(min(j,k),max(j,k),j<k?t[j]:t[k],j<k?t[k]:t[j]);}return d+edge(i,j,t[j],t[i])-edge(i,j,t[i],t[j]);}
int flipped(vector<int> const &t,int i){int n=t.size();int d=0;for(int j=0;j<n;j++)if(j!=i){int x=min(i,j),y=max(i,j);d+=edge(x,y,i<j?-t[i]:t[j],i<j?t[j]:-t[i])-edge(x,y,t[x],t[y]);}return d;}
int main(int argc, char**argv){int n=argc>1?atoi(argv[1]):11;int batches=argc>2?atoi(argv[2]):150;int steps=argc>3?atoi(argv[3]):25000;mt19937_64 rng(20261127ULL+n);uniform_real_distribution<double> unif(0,1);
vector<int> bestt; int best=-1000;
vector<int> fr10={9,2,8,-1,7,-5,6,0,-3,-4};
for(int batch=0;batch<batches;batch++){
vector<int> t(n);iota(t.begin(),t.end(),0);
if(n>=10&&batch%4==0){
    t=fr10;
    while((int)t.size()<n){int pos=rng()%(t.size()+1); for(int&z:t)if(abs(z)>=pos)z=(z>=0?1:-1)*(abs(z)+1); t.insert(t.begin()+pos, (rng()&1)?pos:-pos);}
    for(int it=0;it<batch%11;it++){int a=rng()%n,b=rng()%n;if(rng()&1)swap(t[a],t[b]);else t[a]=-t[a];}
}else{shuffle(t.begin(),t.end(),rng);for(int&i:t)if(rng()&1)i=-i;}
int s=val(t);double temp0=4.5, temp1=.04;
for(int step=0;step<steps;step++){
 int i=rng()%n,j=rng()%n;
 if(i==j) continue;
 bool sw = (rng()%100)<80;
 int d=0;
 if(sw){if(i>j)swap(i,j);d=swapped(t,i,j);}else d=flipped(t,i);
 double frac=double(step)/steps;double temp=temp0*pow(temp1/temp0,frac);
 if(d>=0 || unif(rng)<exp(double(d)/temp)){
  if(sw)swap(t[i],t[j]);else t[i]=-t[i];s+=d;
  if(s>best){best=s;bestt=t;cout<<"BEST "<<n<<" "<<best<<" step="<<step<<" batch="<<batch<<" t=";for(auto z:t)cout<<z<<",";cout<<endl;}
 }
}
}
cout<<"FINAL "<<n<<" "<<best<<" ";for(auto z:bestt)cout<<z<<",";cout<<endl;
}
