"""Standalone Plotly research atlas, derived exclusively from computed arrays."""
import numpy as np
import networkx as nx
import plotly.graph_objects as go
from plotly.offline import get_plotlyjs
from .neural import NAMES,REGIONS
COLORS=['#94a3b8','#efbe76','#e58dc5','#75b9f1','#78d9c5']
CSS='''*{box-sizing:border-box}body{margin:0;background:#0a1020;color:#e9eef8;font:15px/1.6 system-ui,sans-serif}main{max-width:1450px;margin:auto;padding:30px 24px}header{border-bottom:1px solid #35445e;padding:22px 0 30px}h1{font-size:clamp(35px,6vw,76px);line-height:1;letter-spacing:-.06em;margin:12px 0}h2{font-size:28px;letter-spacing:-.035em;margin:38px 0 10px}h3{margin:0;font-size:17px}p{color:#bac5d8;margin:8px 0 14px}small,.kicker{color:#78d9c5;text-transform:uppercase;letter-spacing:.14em;font-size:12px}nav{display:flex;flex-wrap:wrap;gap:12px;margin:20px 0}a{color:#9fe0d6}nav a{border:1px solid #35445e;border-radius:20px;padding:5px 15px;text-decoration:none}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.metrics{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:20px 0}article,.metric{background:#121c30;border:1px solid #2b3b55;border-radius:14px;padding:16px;min-width:0}.metric strong{display:block;font-size:30px;font-variant-numeric:tabular-nums}.metric span{color:#bdc9db;font-size:13px}.note{border-left:3px solid #efbe76;padding:8px 14px;background:#1c2334;color:#e9d8bb}footer{border-top:1px solid #35445e;margin-top:35px;padding-top:20px}@media(max-width:850px){.grid,.metrics{grid-template-columns:1fr}main{padding:18px 12px}}'''

def render(path,nr,qs,cr,cc,m):
    s=[f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>ARCANA III | Research atlas</title><style>{CSS}</style><script>{get_plotlyjs()}</script></head><body><main><header><div class="kicker">ARCANA / 03 · reproducible computational laboratory</div><h1>Geometry of affect.<br>Physics of temporal order.</h1><p>Three independent models · synthetic neural networks · exact Floquet dynamics · classical counterexample.</p><nav><a href="#affect">Affective geometry</a><a href="#quantum">Quantum order</a><a href="#classical">Classical control</a><a href="#methods">Methods</a></nav><div class="note">No empirical brain data. No claim that love is a time crystal, consciousness is quantum, or hidden physical dimensions exist. All scores are model diagnostics.</div></header>']
    counter=0
    def panel(title,desc,f):
        nonlocal counter
        f.update_layout(template='plotly_dark',height=425,paper_bgcolor='#121c30',plot_bgcolor='#121c30',font=dict(color='#e9eef8',size=12),margin=dict(l=50,r=30,t=50,b=85),legend=dict(orientation='h',y=-.22),uirevision='arcana')
        s.append(f'<article><h3>{title}</h3><p>{desc}</p>'+f.to_html(full_html=False,include_plotlyjs=False,div_id=f'fig{counter}',config={'responsive':True,'displaylogo':False})+'</article>');counter+=1
    def section(id,title,desc):s.append(f'<h2 id="{id}">{title}</h2><p>{desc}</p><div class="grid">')
    n=m['neural']; qstat=m['quantum'][str(m['sizes'][-1])]; c=m['classical']; q=qs[-1]; e=int(np.argmin(abs(q['eps']-m['epsilon']))); j=int(np.argmin(abs(q['couplings']-m['J']))); t=nr['t']; held=nr['split']
    s.append(f'<div class="metrics"><div class="metric"><small>Neural contrast</small><strong>{n["difference"]:+.3f}</strong><span>Affiliation minus matched permutation</span></div><div class="metric"><small>Quantum contrast</small><strong>{qstat["interaction_vs_control"]["difference"]:+.3f}</strong><span>Local Q₂ · interacting minus J=0 · N={q["n"]}</span></div><div class="metric"><small>Classical contrast</small><strong>{c["difference"]:+.3f}</strong><span>Pinning + coupling vs neither</span></div></div>')
    section('affect','01 / Affective geometry','Five conditions, matched permutations and a projection learned only from training realizations.')
    for key,title,desc,labels in [('coord','Affective state trajectories','Authored proxies, not biological dimensions.',('Reward','Bond','Safety')),('projection','Out-of-sample PCA','Basis fitted on training realizations; held-out mean trajectories.',('PC1','PC2','PC3'))]:
        f=go.Figure()
        for k,name in enumerate(NAMES):
            v=nr[key][k,held:].mean(0); f.add_trace(go.Scatter3d(x=v[:,0],y=v[:,1],z=v[:,2],mode='lines',line=dict(color=COLORS[k],width=5),name=name,customdata=t,hovertemplate='t=%{customdata:.1f}<br>%{x:.3f}, %{y:.3f}, %{z:.3f}'))
        f.update_scenes(xaxis_title=labels[0],yaxis_title=labels[1],zaxis_title=labels[2]);panel(title,desc,f)
    f=go.Figure()
    for k,name in enumerate(NAMES):
        v=nr['index'][k,held:];lo,hi=np.quantile(v,[.1,.9],axis=0);f.add_trace(go.Scatter(x=np.r_[t,t[::-1]],y=np.r_[hi,lo[::-1]],fill='toself',fillcolor=COLORS[k],opacity=.10,line=dict(width=0),hoverinfo='skip',showlegend=False));f.add_trace(go.Scatter(x=t,y=v.mean(0),name=name,line=dict(color=COLORS[k],width=2)))
    f.update_yaxes(title='L proxy',range=[0,1]);f.update_xaxes(title='Model time');panel('Affective index over time','Means and 10–90% between-realization quantiles, not confidence intervals.',f)
    f=go.Figure(); ind=nr['index'][:,held:][:,:,nr['active']].mean(-1)
    for k,name in enumerate(NAMES):f.add_trace(go.Box(y=ind[k],name=name,marker_color=COLORS[k],boxpoints='all',jitter=.35,pointpos=0))
    f.update_yaxes(title='Mean L proxy');panel('Matched-drive experiment','Permutation preserves the exact multiset of drive values. Measures assignment sensitivity in this model.',f)
    g=nx.from_numpy_array(nr['sc']); pos=nx.spring_layout(g,seed=21,dim=3); xyz=np.array([pos[i] for i in g]); ex,ey,ez=[],[],[]
    for a,b in g.edges:ex.extend([xyz[a,0],xyz[b,0],None]);ey.extend([xyz[a,1],xyz[b,1],None]);ez.extend([xyz[a,2],xyz[b,2],None])
    x=nr['states'][2,held:].mean(0);f=go.Figure([go.Scatter3d(x=ex,y=ey,z=ez,mode='lines',line=dict(color='#586c8f',width=2),hoverinfo='skip',showlegend=False),go.Scatter3d(x=xyz[:,0],y=xyz[:,1],z=xyz[:,2],mode='markers+text',text=REGIONS,marker=dict(size=10,color=x[0].tolist(),cmin=0,cmax=1,colorscale='Plasma',colorbar=dict(title='Rate')),showlegend=False)])
    f.update_scenes(xaxis_visible=False,yaxis_visible=False,zaxis_visible=False);f.update_layout(sliders=[dict(currentvalue=dict(prefix='Model time '),steps=[dict(label=f'{t[i]:.1f}',method='restyle',args=[{'marker.color':[x[i].tolist()]},[1]]) for i in np.linspace(0,len(t)-1,31,dtype=int)])]);panel('Dynamic connectome','NetworkX graph layout, not anatomical locations. Slider changes mean held-out affiliation activity.',f)
    panel('Structural input matrix','Synthetic by default; not empirical tractography.',go.Figure(go.Heatmap(z=nr['sc'],x=REGIONS,y=REGIONS,colorscale='Viridis')))
    f=go.Figure()
    for key,label,col in [('difference','Full network',COLORS[2]),('gain_zero_contrast','Gain = 0',COLORS[1]),('gain_interaction','Difference of contrasts',COLORS[3])]:
        a=n if key=='difference' else n[key]; v=a['difference'];lo,hi=a['ci95'];f.add_trace(go.Bar(x=[label],y=[v],marker_color=col,showlegend=False,error_y=dict(type='data',symmetric=False,array=[hi-v],arrayminus=[v-lo])))
    f.update_yaxes(title='Paired contrast');panel('Network ablation: gain zero','Separates effect already encoded by readout/drives from model network contribution. Intervals are paired bootstrap.',f)
    s.append('</div>');section('quantum','02 / Finite quantum temporal order','Exact state-vector evolution with paired disorder and random product initial states. Q₂ is a finite-window diagnostic, not a phase classifier.')
    f=go.Figure()
    for i,qq in enumerate(qs):f.add_trace(go.Heatmap(x=qq['eps']*100,y=qq['couplings'],z=qq['q'].mean(-1),zmin=0,zmax=1,colorscale='Plasma',visible=i==len(qs)-1,colorbar=dict(title='Q₂ local')))
    f.update_layout(updatemenus=[dict(active=len(qs)-1,buttons=[dict(label=f'N={qq["n"]}',method='update',args=[{'visible':[k==i for k in range(len(qs))]}]) for i,qq in enumerate(qs)],x=0,y=1.15)]);f.update_xaxes(title='Pulse error (%)');f.update_yaxes(title='J');panel('Rigidity map','Switch system size in the dropdown. Mean late-window local subharmonic projection.',f)
    f=go.Figure()
    for i,qq in enumerate(qs):
        for jj,label,dash in [(0,'J=0','dot'),(j,'interacting','solid')]:
            v=qq['q'][jj];f.add_trace(go.Scatter(x=qq['eps']*100,y=v.mean(-1),error_y=dict(type='data',array=v.std(-1,ddof=1)/np.sqrt(v.shape[-1])),name=f'N={qq["n"]} {label}',line=dict(color=COLORS[i],dash=dash)))
    f.update_xaxes(title='Pulse error (%)');f.update_yaxes(title='Local Q₂',range=[0,1.08]);panel('Finite-size comparison','Standard error over disorder/initial-state pairs; not extrapolation to thermodynamic limit.',f)
    f=go.Figure();r=int(np.argmin(abs(q['signs'].sum(-1))))
    for a,label,color in [(q['local'][j,e,r],'local memory',COLORS[2]),(q['global_m'][j,e,r],'global magnetization',COLORS[3]),(q['local'][0,e,r],'local J=0',COLORS[1])]:f.add_trace(go.Scatter(x=np.arange(1,q['cycles']+1),y=a,name=label,line=dict(color=color)))
    f.update_xaxes(title='Floquet cycle');f.update_yaxes(title='Observable');panel('Hidden local order','Illustration selected for minimal initial net magnetization, not representative of the ensemble.',f)
    f=go.Figure(go.Scatter(x=q['q_global'][j,e],y=q['q'][j,e],mode='markers',marker=dict(size=10,color=np.abs(q['signs'].mean(-1)),colorscale='Viridis',colorbar=dict(title='|M(0)|')),customdata=q['initial'],hovertemplate='Qglobal=%{x:.3f}<br>Qlocal=%{y:.3f}<br>state=%{customdata}'));f.add_trace(go.Scatter(x=[0,1],y=[0,1],mode='lines',line=dict(dash='dot',color='#8593a9'),showlegend=False));f.update_xaxes(title='Global Q₂',range=[-.03,1.03]);f.update_yaxes(title='Local Q₂',range=[-.03,1.03]);panel('Diagnostic blind spot','Global magnetization can cancel when local memories oscillate in opposite sectors.',f)
    f=go.Figure(go.Heatmap(z=q['entropy'].mean(-1),x=q['eps']*100,y=q['couplings'],colorscale='Viridis',colorbar=dict(title='bits')));f.update_xaxes(title='Pulse error (%)');f.update_yaxes(title='J');panel('Bipartite entanglement entropy','Final-cycle pure-state entropy, averaged over realizations; not a consciousness metric.',f)
    f=go.Figure(go.Heatmap(z=q['site_q'][j,e],x=[f'spin {i}' for i in range(q['n'])],y=np.arange(q['q'].shape[-1]),zmin=0,zmax=1,colorscale='Plasma'));f.update_yaxes(title='Realization');panel('Site-resolved temporal response','Each row is a separate disorder/product-state realization.',f)
    s.append('</div>');section('classical','03 / Classical counterexample','Explicit twofold pinning can sustain a subharmonic response without quantum mechanics. A large Q₂ alone is not unique to a time-crystalline phase.')
    f=go.Figure(go.Heatmap(z=cr['q'].mean(-1),x=cr['eps']*100,y=cr['pins'],zmin=0,zmax=1,colorscale='Plasma'));f.update_xaxes(title='Pulse error (%)');f.update_yaxes(title='Pinning amplitude');panel('Classical response map','Coupled kicked angles with explicit Z₂ pinning, not a model of neural tissue.',f)
    f=go.Figure()
    for arr,label,color in [(cr['q'][3],'pin + coupling',COLORS[2]),(cc['q'][0],'neither',COLORS[1]),(q['q'][j],'quantum interacting',COLORS[3])]:f.add_trace(go.Scatter(x=q['eps']*100,y=arr.mean(-1),name=label,line=dict(color=color)))
    f.update_xaxes(title='Pulse error (%)');f.update_yaxes(title='Local Q₂',range=[0,1.02]);panel('Same diagnostic, different mechanisms','Dimensionless observables, not a physical mapping between systems.',f)
    f=go.Figure(go.Bar(x=['Neither','Coupling only','Pin only','Both'],y=[c['mean_b'],c['coupling_only'],c['pin_only'],c['mean_a']],marker_color=COLORS[:4]));f.update_yaxes(title='Local Q₂',range=[0,1.05]);panel('Classical 2 × 2 control','Explicit pinning and coupling are separately removed at the target pulse error.',f)
    s.append(f'</div><h2 id="methods">04 / Reproducibility and boundaries</h2><p>Seed {m["seed"]} · {m["cycles"]} cycles · {m["quantum_reps"]} paired realizations per quantum grid cell · {m["neural_reps"]} synthetic neural realizations. Intervals and data are in summary.json and NPZ/CSV files. Exploratory contrasts; no human participants or experimental validation.</p><p>References: <a href="https://doi.org/10.1093/cercor/bhae331">Rinne et al. (2024)</a> · <a href="https://doi.org/10.1103/PhysRevLett.118.030401">Yao et al. (2017)</a> · <a href="https://doi.org/10.1038/s41586-021-04257-w">Mi et al. (2022)</a>.</p><footer>ARCANA III / model atlas · {counter} interactive plots · offline · synthetic data only</footer></main>');s.append(FALLBACK);s.append('</body></html>');path.write_text(''.join(s),encoding='utf-8')


# A two-dimensional fallback preserves usability in browsers without WebGL.
FALLBACK = r"""<script>
(async function(){
 const el=document.createElement('canvas'); let gl=null;
 try {gl=el.getContext('webgl2') || el.getContext('webgl');}catch(e){}
 if(gl){const ext=gl.getExtension('WEBGL_lose_context');if(ext)ext.loseContext();}
 const ids=['fig0','fig1','fig4'];
 for(const id of ids){
   const g=document.getElementById(id);
   const orig=g.data.map(t=>({...t})); const layout={...g.layout};
   const button=document.createElement('button');button.textContent='Switch to 2D view';button.style.cssText='color:#e9eef8;background:#24344e;border:1px solid #536984;border-radius:8px;padding:6px 12px;cursor:pointer';g.parentElement.insertBefore(button,g);
   let two=false;
   async function toggle(){
     if(!two){
       const converted=g.data.map(t=>{const a={...t,type:'scatter'};delete a.z;delete a.hovertemplate;return a;});
       const l={...layout};delete l.scene;l.xaxis={title:layout.scene?.xaxis?.title?.text || '',visible:id!=='fig4'};l.yaxis={title:layout.scene?.yaxis?.title?.text || '',visible:id!=='fig4'};
       await Plotly.react(g,converted,l,{responsive:true,displaylogo:false});two=true;button.textContent='Switch to 3D view';
     }else{
       const data=orig.map((t,i)=>({...t,marker:g.data[i]?.marker||t.marker}));
       await Plotly.react(g,data,layout,{responsive:true,displaylogo:false});two=false;button.textContent='Switch to 2D view';
     }
   }
   button.onclick=()=>toggle();
   if(!gl){await toggle();button.disabled=true;button.textContent='2D fallback · WebGL unavailable';}
 }
 window.__arcanaReady=true;
})();
</script>"""
