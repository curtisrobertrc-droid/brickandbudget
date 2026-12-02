# Trade business tools (exec'd from build.py after tax.py)
MM_SLUG="margin-markup-calculator"
MM_SB=f"{SB}/app/?utm_source=brickandbudget&utm_medium=referral&utm_campaign={MM_SLUG}"
t6="Margin vs Markup Calculator UK for Trades"
mm_faq=[
("What is the difference between margin and markup?","Both use the same profit figure. Margin divides the profit by the selling price; markup divides it by the cost. A job that costs &pound;3,000 and is priced at &pound;4,000 makes &pound;1,000 profit: a 25% margin but a 33.3% markup."),
("How do I convert margin to markup?","Markup = margin &divide; (1 &minus; margin). A 20% margin is 0.2 &divide; 0.8 = 25% markup. A 30% margin is 0.3 &divide; 0.7 = 42.9% markup."),
("How do I convert markup to margin?","Margin = markup &divide; (1 + markup). A 50% markup is 0.5 &divide; 1.5 = 33.3% margin. A 100% markup (doubling the cost) is a 50% margin."),
("Should VAT be included?","No. Work out margin and markup on prices before VAT. VAT is collected for HMRC and is not your profit. If you are VAT registered, add VAT at 20% after you have set the price."),
("What should my cost include?","Everything the job uses: materials and delivery, waste and skip hire, labour (your own time at a fair day rate as well as anyone you pay), subcontractors, plant and tool hire, and fuel. Overheads such as van, insurance and phone are often covered by adding them to the cost or by aiming for a higher margin."),
]
mm_body=f'''<p class="note"><a href="/">Home</a> / Trade business</p><h1>{t6}</h1><p class="lead">Price a job from its cost, or check what margin and markup a quote really gives you. A 25% margin is not a 25% markup: on a &pound;3,000 job the difference is &pound;250.</p>
<div class="card"><div class="inputs">
<label>Job cost before VAT (&pound;)<input id="c" type="number" value="3000" min="0" step="any"></label>
<label>What do you know?<select id="mode" style="display:block;width:100%;margin-top:6px;padding:11px;font-size:17px"><option value="m" selected>Target margin (%)</option><option value="k">Target markup (%)</option><option value="p">Selling price (&pound;)</option></select></label>
<label id="vl">Target margin (%)<input id="v" type="number" value="25" step="any"></label>
<label>VAT registered?<select id="vat" style="display:block;width:100%;margin-top:6px;padding:11px;font-size:17px"><option value="0" selected>No</option><option value="0.2">Yes, add 20% VAT</option></select></label>
</div><div class="out" id="o"></div></div>
<h2>The formulas</h2>
<ol>
<li><strong>Profit</strong> = selling price &minus; cost (both before VAT).</li>
<li><strong>Margin</strong> = profit &divide; selling price &times; 100.</li>
<li><strong>Markup</strong> = profit &divide; cost &times; 100.</li>
<li><strong>Price for a target margin</strong> = cost &divide; (1 &minus; margin). For 25%, divide by 0.75.</li>
<li><strong>Price for a target markup</strong> = cost &times; (1 + markup). For 25%, multiply by 1.25.</li>
</ol>
<h2>Worked examples</h2>
<div class="card"><p><strong>Target margin.</strong> A job costs &pound;3,000 and you want a 25% margin. Price = &pound;3,000 &divide; 0.75 = &pound;4,000. Profit &pound;1,000, which is a 33.3% markup. Adding 25% to cost instead would give &pound;3,750 and only a 20% margin.</p>
<p><strong>Check a quote.</strong> Cost &pound;5,430, quoted at &pound;6,850. Profit &pound;1,420. Margin = 1,420 &divide; 6,850 = 20.7%. Markup = 1,420 &divide; 5,430 = 26.2%.</p>
<p><strong>VAT registered.</strong> Cost &pound;800, target 30% margin. Price = &pound;800 &divide; 0.7 = &pound;1,142.86 before VAT. Add 20% VAT: &pound;1,371.43 to the customer. The VAT of &pound;228.57 goes to HMRC, so profit stays &pound;342.86.</p></div>
<h2>Quick conversion table</h2>
<div class="card"><table style="width:100%;border-collapse:collapse;font-size:15px"><tr style="text-align:left"><th>Margin</th><th>Markup needed</th><th>Divide cost by</th></tr>
<tr><td>10%</td><td>11.1%</td><td>0.90</td></tr><tr><td>15%</td><td>17.6%</td><td>0.85</td></tr><tr><td>20%</td><td>25.0%</td><td>0.80</td></tr><tr><td>25%</td><td>33.3%</td><td>0.75</td></tr><tr><td>30%</td><td>42.9%</td><td>0.70</td></tr><tr><td>40%</td><td>66.7%</td><td>0.60</td></tr><tr><td>50%</td><td>100.0%</td><td>0.50</td></tr></table></div>
<h2>Get the cost right first</h2>
<p>Margin is only as good as the cost behind it. Most underpriced jobs come from a short materials list: missed fixings, waste allowance, delivery and the second trip to the merchant.</p>
<div class="card sb-cta"><p><strong>Plan the whole job.</strong> Build a full materials list and compare prices from UK suppliers in <a href="{MM_SB}">SmartBuild</a>, then use that total as your cost here.</p></div>
'''+related_box(['job','pipeline','starter'], 'Related template')+'''
<h2>Frequently asked questions</h2>'''+"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in mm_faq)+'''
<h2>Related tools</h2><div class="grid"><a href="/vat-calculator/"><strong>VAT calculator</strong>Add or remove 20% VAT.</a><a href="/cis-deduction-calculator/"><strong>CIS deduction calculator</strong>20%, 30% or gross on labour only.</a><a href="/sole-trader-tax-calculator/"><strong>Take-home pay calculator</strong>Income Tax and Class 4 NI for 2026/27.</a></div>
<p class="note">Estimates only. Margin and markup are worked out on prices before VAT; the 20% standard rate is from <a href="https://www.gov.uk/vat-rates">GOV.UK VAT rates</a> (checked 18 November 2026).</p>
<script>
const g=i=>document.getElementById(i),n=i=>+g(i).value||0,f=x=>"£"+x.toLocaleString("en-GB",{minimumFractionDigits:2,maximumFractionDigits:2}),pc=x=>isFinite(x)?x.toFixed(1)+"%":"n/a";
const LBL={m:"Target margin (%)",k:"Target markup (%)",p:"Selling price before VAT (£)"};
function calc(){const c=n("c"),mode=g("mode").value,v=n("v"),vat=+g("vat").value;g("vl").firstChild.nodeValue=LBL[mode];
let p;if(mode==="m"){if(v>=100){g("o").innerHTML="<div><span>A margin must be below 100%.</span></div>";return}p=c/(1-v/100)}else if(mode==="k"){p=c*(1+v/100)}else{p=v}
const pr=p-c,rows=[["Selling price before VAT",f(p)],["Profit",f(pr)],["Margin (profit ÷ price)",p?pc(pr/p*100):"n/a"],["Markup (profit ÷ cost)",c?pc(pr/c*100):"n/a"]];
if(vat)rows.push(["VAT at 20%",f(p*vat)],["Price to customer inc. VAT",f(p*(1+vat))]);
g("o").innerHTML=rows.map(x=>`<div><span>${x[0]}</span><strong>${x[1]}</strong></div>`).join("")}
let last="m";g("mode").onchange=()=>{const c=n("c"),v=n("v"),m=g("mode").value;let p=last==="m"?c/(1-v/100):last==="k"?c*(1+v/100):v;
if(m==="p")g("v").value=p.toFixed(2);else if(m==="m")g("v").value=p?((p-c)/p*100).toFixed(1):0;else g("v").value=c?((p-c)/c*100).toFixed(1):0;last=m;calc()};
document.querySelectorAll("input").forEach(i=>i.oninput=calc);g("vat").onchange=calc;calc();
</script>'''
page(f"{MM_SLUG}/index.html", t6+" | Brick & Budget",
     "Free UK margin and markup calculator for trades: price a job from cost for a target margin or markup, check a quote, and add 20% VAT.",
     mm_body,
     [{"@context":"https://schema.org","@type":"WebApplication","name":t6,"url":f"{BASE}/{MM_SLUG}/","applicationCategory":"FinanceApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"GBP"}},
      {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":html.unescape(a)}} for q,a in mm_faq]},
      crumbs(t6)])
urls += [f"{MM_SLUG}/"]

# VAT threshold / rolling 12-month turnover checker (added 2026-12-02)
VT_SLUG="vat-threshold-checker"
VT_SB=f"{SB}/app/?utm_source=brickandbudget&utm_medium=referral&utm_campaign={VT_SLUG}"
t7="VAT Threshold Checker UK: Rolling 12-Month Turnover"
vt_faq=[
("What is the VAT threshold in 2026?","The VAT registration threshold is &pound;90,000 of taxable turnover. You must register if your taxable turnover for the last 12 months goes over &pound;90,000, or if you expect it to go over &pound;90,000 in the next 30 days alone. The deregistration threshold is &pound;88,000."),
("Is the VAT threshold based on the tax year?","No. It is a rolling 12 months. At the end of every month, add up your taxable turnover for that month and the 11 months before it. The tax year, your accounting year and the calendar year do not matter."),
("Do I include materials in my turnover?","Yes. Taxable turnover is the value of your sales, not your profit. Materials you supply and charge to the customer are part of the sale, so a &pound;10,000 job counts as &pound;10,000 even if &pound;6,000 of it was materials. Work under the construction domestic reverse charge also counts."),
("When do I have to register?","Within 30 days of the end of the month in which your rolling total went over &pound;90,000. Your effective date of registration is the first day of the second month after you went over. If your total first goes over in July, you must register by 30 August and you are registered from 1 September."),
("What if I only go over the threshold once?","If your taxable turnover goes over &pound;90,000 temporarily, you can apply to HMRC for a registration exception. You need to show that your taxable turnover in the next 12 months will be below &pound;88,000. HMRC decides; if it refuses, it will register you."),
("What happens if I register late?","You must pay VAT on the sales you made from the date you should have been registered, even if you did not charge your customers VAT. HMRC may also charge a penalty depending on how much you owe and how late you are."),
]
vt_body=f'''<p class="note"><a href="/">Home</a> / Trade business</p><h1>{t7}</h1><p class="lead">Check your rolling 12-month taxable turnover against the &pound;90,000 VAT registration threshold, see how much headroom you have next month, and get your register-by date if you have gone over.</p>
<div class="card"><div class="inputs">
<label>Last complete month<select id="end" style="display:block;width:100%;margin-top:6px;padding:11px;font-size:17px"></select></label>
<label>Already VAT registered?<select id="reg" style="display:block;width:100%;margin-top:6px;padding:11px;font-size:17px"><option value="0" selected>No</option><option value="1">Yes</option></select></label>
<label>Expected taxable turnover in the next 30 days alone (&pound;)<input id="f30" type="number" value="0" min="0" step="any"></label>
</div>
<p class="note" style="margin-top:16px">Taxable turnover for each month (sales before VAT, including materials and zero-rated sales; leave out VAT-exempt and out-of-scope income). Oldest month first.</p>
<div class="inputs" id="months"></div>
<div class="out" id="o"></div></div>
<h2>The formulas</h2>
<ol>
<li><strong>Rolling 12-month turnover</strong> = taxable turnover for the last complete month plus the 11 months before it.</li>
<li><strong>Next month&rsquo;s rolling total</strong> = this month&rsquo;s total &minus; the oldest month + next month&rsquo;s sales.</li>
<li><strong>Headroom next month</strong> = &pound;90,000 &minus; (rolling total &minus; oldest month). This is the most you can invoice next month without going over.</li>
<li><strong>Register by</strong> = the last day of the month you went over + 30 days.</li>
<li><strong>Effective date of registration</strong> = the 1st day of the second month after the month you went over.</li>
<li><strong>Forward test</strong>: if taxable turnover in the next 30 days alone will be over &pound;90,000, register by the end of that 30-day period. The effective date is the date you realised.</li>
</ol>
<h2>Worked examples</h2>
<div class="card"><p><strong>Rolling total goes over.</strong> Your 12 months to August 2026 total &pound;87,900. September 2026 sales are &pound;9,400 and September 2025, which drops out, was &pound;6,500. New total = &pound;87,900 &minus; &pound;6,500 + &pound;9,400 = &pound;90,800, which is over &pound;90,000. September is the month you went over, so register by 30 September + 30 days = 30 October 2026. Effective date: 1 November 2026.</p>
<p><strong>Headroom for next month.</strong> Your 12 months to November 2026 total &pound;84,200, which is 93.6% of the threshold. December 2025, the month that drops out next, was &pound;7,000. Headroom for December 2026 = &pound;90,000 &minus; (&pound;84,200 &minus; &pound;7,000) = &pound;12,800. Invoice up to &pound;12,800 in December and you stay at or under &pound;90,000.</p>
<p><strong>Year-end dates.</strong> If your total first goes over in December 2026, register by 30 January 2027 and you are registered from 1 February 2027. Go over in January 2027 and the deadline is 2 March 2027 (31 January + 30 days), effective 1 March 2027.</p>
<p><strong>One big contract.</strong> On 1 May you agree a &pound;100,000 job that will be paid at the end of May. That is over &pound;90,000 in the next 30 days alone, so register by 30 May. You are registered from 1 May (the GOV.UK example).</p></div>
<h2>What counts as taxable turnover</h2>
<ul>
<li><strong>Include:</strong> standard-rated, reduced-rated and zero-rated sales; materials you charge to customers; work under the construction domestic reverse charge; goods hired or loaned to customers.</li>
<li><strong>Leave out:</strong> VAT-exempt sales (such as residential rent), out-of-scope income, and the sale of capital assets such as your old van or equipment.</li>
<li><strong>Use the sale value, not profit.</strong> A trade with &pound;7,500 a month of sales reaches &pound;90,000 in 12 months whatever its margin.</li>
</ul>
<h2>Thresholds used</h2>
<div class="card"><div class="out">
<div><span>Registration threshold (rolling 12 months or next 30 days alone)</span><strong>&pound;90,000</strong></div>
<div><span>Deregistration threshold (next 12 months)</span><strong>&pound;88,000</strong></div>
<div><span>Standard VAT rate</span><strong>20%</strong></div>
</div></div>
<h2>Know the full price before you quote</h2>
<p>Close to the threshold, every quote matters. Once you are registered, 20% VAT goes on your labour and materials for customers who cannot reclaim it, so price jobs from an accurate cost.</p>
<div class="card sb-cta"><p><strong>Plan the whole job.</strong> Build a full materials list and compare prices from UK suppliers in <a href="{VT_SB}">SmartBuild</a>, then price the job with our <a href="/margin-markup-calculator/">margin vs markup calculator</a>.</p></div>
'''+related_box(['vat','job','starter'], 'Related template')+'''
<h2>Frequently asked questions</h2>'''+"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in vt_faq)+'''
<h2>Related tools</h2><div class="grid"><a href="/vat-calculator/"><strong>VAT calculator</strong>Add or remove 20% VAT.</a><a href="/margin-markup-calculator/"><strong>Margin vs markup calculator</strong>Price a job for a target margin.</a><a href="/sole-trader-tax-calculator/"><strong>Take-home pay calculator</strong>Income Tax and Class 4 NI for 2026/27.</a></div>
<h2>Sources</h2><ul>
<li><a href="https://www.gov.uk/register-for-vat">GOV.UK: Register for VAT (when to register, effective dates, exceptions)</a></li>
<li><a href="https://www.gov.uk/how-vat-works/vat-thresholds">GOV.UK: VAT thresholds (&pound;90,000 registration, &pound;88,000 deregistration)</a></li>
<li><a href="https://www.gov.uk/government/publications/vat-notice-7001-should-i-be-registered-for-vat/vat-notice-7001-should-i-be-registered-for-vat">GOV.UK: VAT Notice 700/1, who should register for VAT</a></li>
</ul>
<p class="note">Checked against GOV.UK on 2 December 2026. Estimates only, not tax advice. The register-by date assumes the month shown is the first month your rolling total went over &pound;90,000; check earlier months too.</p>
<script>
const g=i=>document.getElementById(i),f=x=>"£"+x.toLocaleString("en-GB",{minimumFractionDigits:2,maximumFractionDigits:2});
const TH=90000,DE=88000,MN=["January","February","March","April","May","June","July","August","September","October","November","December"];
const DEF=[7000,5200,5800,6400,7100,7600,8200,7900,7300,6900,7400,7400];
const ds=d=>d.getUTCDate()+" "+MN[d.getUTCMonth()]+" "+d.getUTCFullYear();
function regBy(y,m){return new Date(Date.UTC(y,m,0)+30*864e5)}
function effDate(y,m){return new Date(Date.UTC(y,m+1,1))}
function mlabel(y,m,k){const d=new Date(Date.UTC(y,m-1+k,1));return MN[d.getUTCMonth()].slice(0,3)+" "+d.getUTCFullYear()}
function vatCheck(v,y,m,reg,f30){const tot=v.reduce((a,b)=>a+b,0),head=TH-(tot-v[0]),pct=tot/TH*100;
const st=tot>TH?"Over the threshold":pct>=80?"Approaching (80% or more)":"Under the threshold";
const rows=[["Rolling 12-month taxable turnover",f(tot)],[tot>TH?"Over the threshold by":"Headroom to £90,000",f(Math.abs(TH-tot))],["Share of threshold",pct.toFixed(1)+"%"],["Status",st],["Monthly average",f(tot/12)]];
if(!reg){rows.push(["Most you can invoice in "+mlabel(y,m,1)+" without going over",head>0?f(head):f(0)]);
if(tot>TH)rows.push(["Register by (if "+MN[m-1]+" is the first month over)",ds(regBy(y,m))],["Effective date of registration",ds(effDate(y,m))]);
if(f30>TH)rows.push(["Forward test (next 30 days alone)","Over: register within 30 days of the date you realised; effective from that date"])}
else rows.push(["Deregistration",tot<DE?"Under £88,000: you can apply to cancel if you expect the next 12 months to be under £88,000":"At or over £88,000: keep your registration"]);
return {tot,head,pct,st,rows}}
function months(){const [y,m]=g("end").value.split("-").map(Number),box=g("months"),old=[...box.querySelectorAll("input")].map(i=>i.value);
box.innerHTML=Array.from({length:12},(_,k)=>`<label>${mlabel(y,m,k-11)}<input id="m${k}" type="number" min="0" step="any" value="${old.length?old[k]:DEF[k]}"></label>`).join("");
box.querySelectorAll("input").forEach(i=>i.oninput=calc);calc()}
function calc(){const [y,m]=g("end").value.split("-").map(Number),v=Array.from({length:12},(_,k)=>+g("m"+k).value||0);
const r=vatCheck(v,y,m,g("reg").value==="1",+g("f30").value||0);g("o").innerHTML=r.rows.map(x=>`<div><span>${x[0]}</span><strong>${x[1]}</strong></div>`).join("")}
(function(){const now=new Date(),e=g("end");let opts="";for(let k=-1;k>=-36;k--){const d=new Date(Date.UTC(now.getFullYear(),now.getMonth()+k,1));const val=d.getUTCFullYear()+"-"+(d.getUTCMonth()+1);opts+=`<option value="${val}">${MN[d.getUTCMonth()]} ${d.getUTCFullYear()}</option>`}
e.innerHTML=opts;e.onchange=months;g("reg").onchange=calc;g("f30").oninput=calc;months()})();
</script>'''
page(f"{VT_SLUG}/index.html", t7+" | Brick & Budget",
     "Free UK VAT threshold checker: add up your rolling 12-month taxable turnover, see your headroom to £90,000 and get your register-by and effective dates.",
     vt_body,
     [{"@context":"https://schema.org","@type":"WebApplication","name":t7,"url":f"{BASE}/{VT_SLUG}/","applicationCategory":"FinanceApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"GBP"}},
      {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":html.unescape(a)}} for q,a in vt_faq]},
      crumbs(t7)])
urls += [f"{VT_SLUG}/"]
