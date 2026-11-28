#include <bits/stdc++.h>
using namespace std;
int score(const vector<int>& p){int n=p.size(),s=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)s+=max(j-i,abs(p[i]-p[j]));return s;}
int main(int argc,char**argv){int hi=argc>1?atoi(argv[1]):10;
for(int n=3;n<=hi;n++){vector<int> p(n);iota(p.begin(),p.end(),0);int best=-1;vector<int> arg;long long count=0;
do{int v=score(p);if(v>best){best=v;arg=p;}count++;}while(next_permutation(p.begin(),p.end()));
cout<<"n="<<n<<" L_A="<<best<<" Q_A="<<fixed<<setprecision(1)<<(double)n*n*(n-1)/4<<" permutation=";for(auto z:arg)cout<<z<<",";cout<<" count="<<count<<"\n";}
}
