document.addEventListener("DOMContentLoaded",()=>{
  const year=document.getElementById("year"); if(year) year.textContent=new Date().getFullYear();
  const toggle=document.querySelector(".menu-toggle"),nav=document.querySelector(".main-nav");
  if(toggle&&nav){toggle.addEventListener("click",()=>{const open=nav.classList.toggle("open");toggle.setAttribute("aria-expanded",String(open));toggle.textContent=open?"×":"☰"});nav.querySelectorAll("a").forEach(a=>a.addEventListener("click",()=>{nav.classList.remove("open");toggle.setAttribute("aria-expanded","false");toggle.textContent="☰"}))}
  document.querySelectorAll("form[data-mailto-form]").forEach(form=>{
    const params=new URLSearchParams(location.search);
    for(const [key,value] of params){const field=form.elements.namedItem(key);if(field&&field.tagName==="SELECT"){[...field.options].forEach(o=>{if(o.value.toLowerCase()===value.toLowerCase()||o.text.toLowerCase()===value.toLowerCase())field.value=o.value})}else if(field&&!field.value)field.value=value}
    form.addEventListener("submit",e=>{e.preventDefault();if(!form.reportValidity())return;
      const data=new FormData(form),lines=[];for(const [key,value] of data.entries()){if(String(value).trim())lines.push(key.replace(/[_-]/g," ").replace(/\b\w/g,c=>c.toUpperCase())+": "+value)}
      const subject=encodeURIComponent("EMMTEC website enquiry — "+(data.get("service")||data.get("interest")||"General enquiry"));
      const body=encodeURIComponent(lines.join("\n"));const mailto="mailto:info@emmtecsystemsinternational.com.ng?subject="+subject+"&body="+body;
      const status=form.querySelector('[role="status"]'),fallback=form.querySelector(".mailto-fallback");if(fallback){fallback.href=mailto;fallback.hidden=false}if(status)status.textContent="Your enquiry is ready. Your email application should open. If it does not, use the manual email link below. No booking or application has been submitted yet.";window.location.href=mailto;
    });
  });
});