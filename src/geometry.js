import {Vector3,Matrix4} from 'three';
export function projectCube(frame){const m=new Matrix4().makeRotationY(frame*0.025);return Array.from({length:8},(_,i)=>{const v=new Vector3(i&1?1:-1,i&2?1:-1,i&4?1:-1).applyMatrix4(m);const p=160/(4-v.z);return [v.x*p,v.y*p];});}
