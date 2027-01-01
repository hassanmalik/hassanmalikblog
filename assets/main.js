const mobileMenu=document.querySelector('.mobile-menu');
if(mobileMenu){
  document.addEventListener('keydown',event=>{
    if(event.key==='Escape'&&mobileMenu.open){mobileMenu.open=false;mobileMenu.querySelector('summary').focus();}
  });
  document.addEventListener('click',event=>{if(!mobileMenu.contains(event.target))mobileMenu.open=false;});
}

const filterButtons=[...document.querySelectorAll('.filter-button')];
const publicationCards=[...document.querySelectorAll('.publication-card')];
const resultCount=document.querySelector('[data-results-count]');
if(filterButtons.length&&publicationCards.length){
  filterButtons.forEach(button=>button.addEventListener('click',()=>{
    const kind=button.dataset.filterKind;
    const value=button.dataset.filterValue;
    filterButtons.forEach(candidate=>candidate.setAttribute('aria-pressed',String(candidate===button)));
    let visible=0;
    publicationCards.forEach(card=>{
      const matches=kind==='all'||card.dataset[kind]===value;
      card.hidden=!matches;
      if(matches)visible+=1;
    });
    if(resultCount)resultCount.textContent=`Showing ${visible} articles`;
  }));
}

const reducedMotion=window.matchMedia('(prefers-reduced-motion: reduce)');
const motionCueSelectors=['.section-head','.pillar-card','.experience-lens article'];
const motionCues=[...document.querySelectorAll(motionCueSelectors.join(','))];
motionCues.forEach((element,index)=>{
  element.setAttribute('data-motion-cue',String(index));
  element.style.setProperty('--cue-delay',`${Math.min(index%4,3)*55}ms`);
});
const revealPassedCues=()=>{
  motionCues.forEach(element=>{
    if(element.getBoundingClientRect().top<innerHeight*.94)element.classList.add('is-visible');
  });
};

if(reducedMotion.matches){
  motionCues.forEach(element=>element.classList.add('is-visible'));
}else{
  document.documentElement.classList.add('motion-ready');
  const cueObserver=new IntersectionObserver(entries=>{
    entries.forEach(entry=>{
      if(entry.isIntersecting){
        entry.target.classList.add('is-visible');
        cueObserver.unobserve(entry.target);
      }
    });
  },{rootMargin:'0px 0px -8%',threshold:.12});
  motionCues.forEach(element=>cueObserver.observe(element));
  revealPassedCues();
  let cueTicking=false;
  addEventListener('scroll',()=>{
    if(!cueTicking){
      cueTicking=true;
      requestAnimationFrame(()=>{revealPassedCues();cueTicking=false;});
    }
  },{passive:true});
}
