"use strict";
const el = id => document.getElementById(id);
const colors = ["#0055a0", "#b43b15", "#00816a", "#783ba7", "#865807"];
const methods = {equal:"Đa thức nút đều", cheb:"Chebyshev", natural:"Spline tự nhiên", clamped:"Spline kẹp", line:"Tuyến tính"};
function sci(x) {
    if (x === 0 || x >= 0.01 && x < 1000)
        return x.toLocaleString("vi-VN", {maximumSignificantDigits:4});
    const [mantissa, power] = x.toExponential(3).split("e");
    return mantissa.replace(".", ",")+" × 10<sup>"+Number(power)+"</sup>";
}
const num = x => Number(x.toPrecision(3)).toLocaleString("vi-VN", {maximumSignificantDigits:3});
let mode = "poly";

function chart(series, a, b, log, selected, axis) {
    const width = Math.max(285, el("plot").clientWidth), height = width < 500 ? 270 : 350;
    const left = 59, right = width-22, bottom = height-43;
    const values = series.flatMap(s => s.y).filter(v => !log || v > 0);
    const low = log ? Math.floor(Math.log10(Math.min(...values))) - (mode==="atm"?1:0) : Math.min(0,...values);
    const high = log ? Math.ceil(Math.log10(Math.max(...values))) : Math.max(0,...values);
    const X = x => left+(x-a)/(b-a)*(right-left);
    const Y = y => bottom-(y-low)/(high-low || 1)*(bottom-17);
    const text = (x,y,v,anchor="middle") => '<text x="'+x+'" y="'+y+'" text-anchor="'+anchor+'">'+v+'</text>';
    const line = (x,y,u,v,c) => '<path d="M'+x+' '+y+' L'+u+' '+v+'" stroke="'+c+'"/>';
    let svg = '<svg viewBox="0 0 '+width+' '+height+'" role="img" aria-labelledby="title" font-size="12" fill="#415669">';
    for(let i=0;i<=4;i++) {
        const v = low+i*(high-low)/4;
        const y = log ? Math.round(v) : Math.abs(v)<1e-12*(high-low)?0:v;
        if (log && i && y === Math.round(low+(i-1)*(high-low)/4)) continue;
        svg += line(left,Y(y),right,Y(y),"#dce4ec")+text(left-6,Y(y)+4,log ? "10^"+y : Math.abs(y)<.01 && y ? y.toExponential(1) : num(y),"end");
    }
    if(!log) svg+=line(left,Y(0),right,Y(0),"#9aaec1");
    const ticks = mode==="atm" ? [0,1,2] : log ? [3,8,13,18,25] : [a,(3*a+b)/4,(a+b)/2,(a+3*b)/4,b];
    ticks.forEach(x => svg+=text(X(x),bottom+18,mode==="atm" ? "ABC"[x] : num(x)));
    svg+=text((left+right)/2,height-4,axis);
    if (selected) svg+=line(X(selected),12,X(selected),bottom,"#57738f");
    for(const s of series) {
        if(mode==="atm") {
            const x=X(s.i), y=Y(Math.log10(s.y[0]));
            svg+='<rect x="'+(x-13)+'" y="'+y+'" width="26" height="'+(bottom-y+1)+'" fill="'+s.color+'"/>';
            continue;
        }
        let path="", pen="M";
        s.y.forEach((v,i)=>{
            if(log && v<=0) {pen="M";return;}
            const x=X(a+i*(b-a)/(s.y.length-1)), y=Y(log?Math.log10(v):v);
            path+=pen+x.toFixed(2)+" "+y.toFixed(2);pen="L";
            if(log) svg+='<circle cx="'+x+'" cy="'+y+'" r="'+(i+3===selected?4:2)+'" fill="'+s.color+'"/>';
        });
        svg+='<path fill="none" d="'+path+'" stroke="'+s.color+'" stroke-width="2" '+(s.dash?'stroke-dasharray="5 4"':'')+'/>';
        for(const [x,y] of s.nodes || []) svg+='<circle cx="'+X(x)+'" cy="'+Y(mode==="q"?0:y)+'" r="3.3" stroke="white" fill="'+s.color+'"/>';
    }
    el("plot").innerHTML=svg+"</svg>";
}

function render(){
    const n=+el("nodes").value, fn=el("fn").value, data=mau[fn], row=data.rows[n];
    const atm=mode==="atm", rate=mode==="rate", q=mode==="q";
    el("n").value=n;
    el("case").hidden=atm;
    el("steps").hidden=!atm;
    el("count").hidden=atm;
    for(const btn of el("modes").children) btn.setAttribute("aria-pressed",btn.value===mode);
    const series=[];
    let tip, title, ref;
    if(atm){
        const r=mau.atm[el("step").selectedIndex];
        title="Sai số tương đối lớn nhất của mật độ · thang log";
        ["A · Đều","B · Thêm mép tầng","C · Tách tầng"].forEach((label,i)=>{
            const value=r["ABC"[i]];
            series.push({i,label:label+" ("+(i?r.N_BC:r.N_A)+" nút)",color:colors[i],y:[value],value});
        });
        chart(series,-.25,2.25,true,null,"Phương án");
        tip="B và C dùng cùng "+r.N_BC+" nút. Tách spline của ln ρ theo tầng làm sai số giảm khoảng "+Math.round(r.B_C).toLocaleString("vi-VN")+" lần so với B. "+
            (r.N_A===r.N_BC?"A và B trùng nhau vì lưới đã chứa các mép tầng.":"B có thêm bốn nút so với A.");
        ref="T10b";
    } else {
        const keys=rate?Object.keys(methods):mode==="spline"?["natural","clamped","line"]:["equal","cheb"];
        if(!rate && !q) series.push({label:"Hàm gốc",y:data.target,color:"#374151",dash:true});
        for(const key of keys){
            const entry=row[key];
            series.push({label:methods[key],color:colors[Object.keys(methods).indexOf(key)],
                y:rate?Object.values(data.rows).map(r=>r[key].error):q?entry.q:entry.y,
                nodes:rate?null:entry.nodes, value:q?entry.peak:entry.error});
        }
        chart(series,rate?3:data.a,rate?25:1,rate,rate?n:null,rate?"Số nút":"x");
        title=rate?"Sai số lớn nhất theo số nút · thang log":q?"Đa thức nút · giá trị tuyệt đối lớn nhất trên lưới":"Đường nội suy và sai số lớn nhất";
        tip=rate?"Vạch đứng đánh dấu số nút đang chọn. Sai số bằng 0 được bỏ khỏi thang log. Các giá trị gần 10⁻¹⁵ có thể bị chi phối bởi làm tròn.":
            q?"Các chấm đánh dấu nghiệm. Chebyshev tối thiểu hóa cực đại của tích các khoảng cách tới nút trên cả đoạn. Đổi hàm thử chỉ ảnh hưởng đồ thị này nếu miền thay đổi.":
            mode==="spline"?"Spline kẹp dùng đạo hàm thật ở hai đầu. Spline tự nhiên đặt đạo hàm cấp hai bằng 0 ở hai đầu. Các phương pháp ở đây dùng cùng lưới đều.":
            "Nét đứt là hàm gốc. Các chấm cho biết nơi lấy mẫu. Thử hàm Runge với 5, 13 rồi 21 nút và theo dõi hai đầu đoạn.";
        if(fn==="abs" && !q) tip+=" Với |x| và số nút lẻ, 0 là nút đều nên nội suy tuyến tính khớp đúng hàm trong số học chính xác.";
        ref=q?"T9":fn==="abs"?"T6":rate?"T2":mode==="spline"?"T7":fn==="runge"?"T4":"T3";
    }
    el("title").textContent=title;
    el("tip").textContent=tip;
    el("source").href="thi-nghiem.html#"+ref;
    el("stats").innerHTML=series.filter(s=>s.value!==undefined).map(s=>'<div style="border-color:'+s.color+'">'+s.label+'<strong>'+sci(s.value)+'</strong></div>').join("");
}
for(const btn of el("modes").children) btn.onclick=()=>{mode=btn.value;render();};
for(const id of ["fn","nodes","step"]) el(id).oninput=render;
el("reset").onclick=()=>{mode="poly";el("nodes").value=13;el("fn").value="runge";el("step").selectedIndex=2;render();};
window.addEventListener("resize",render);
render();
