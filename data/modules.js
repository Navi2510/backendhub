// Modules shown in the top bar and on Home, in this order.
// A module without "data" shows as not started yet. Topic = ["Name", "YouTube link (optional)"].
// Ids come from position (java-s1-t1-q2), so add new topics at the end of a group: moving one moves its tick and article.
const MODULES=[
  {id:"dsa",name:"DSA",title:"DSA",desc:"Striver's A2Z sheet, 18 steps"},
  {id:"java",name:"Java",title:"Java",desc:"Coder Army playlist, in my own words",data:[
    {title:"OOPs",subs:[{title:"Core ideas",qs:[
      ["Class and Object"],
      ["Stack and Heap: where an object lives"],
      ["Constructor and this keyword"],
      ["Encapsulation"],
      ["Inheritance and super"],
      ["Overloading and Overriding"],
      ["Abstraction: abstract class and interface"],
      ["static and final"]
    ]}]}
  ]},
  {id:"springboot",name:"Spring Boot",desc:"Topics get added after Java"},
  {id:"lld",name:"LLD",desc:"Coder Army playlist, topics get added soon"},
  {id:"hld",name:"HLD",desc:"Topics get added after LLD"}
];
