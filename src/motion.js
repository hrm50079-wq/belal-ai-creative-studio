import gsap from 'gsap';
export function motionAt(frame,fps){const state={x:80,opacity:0};const t=gsap.timeline({paused:true});t.to(state,{x:0,opacity:1,duration:0.8,ease:'power3.out'});t.seek(Math.min(frame/fps,0.8));t.kill();return state;}
