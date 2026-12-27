// Modules shown in the top bar and on Home, in this order.
// A module without "data" shows as not started yet. Topic = ["Name", "YouTube link (optional)"].
// Ids come from position (java-s1-t1-q2), so add new topics at the end of a group: moving one moves its tick and article.
const MODULES=[
  {id:"dsa",about:"Striver's A2Z sheet: 453 questions in 18 steps.",name:"DSA",title:"Striver's A2Z DSA Sheet",desc:"18 steps · 61 sub-topics · 453 questions · tick or ★ to mark, everything saves automatically"},
  {id:"java",about:"OOPs, collections, exceptions and multithreading. All 57 lectures of the Coder Army playlist are ready.",name:"Java",title:"Java, from basics to multithreading",desc:"57 lectures of the Coder Army playlist, articles from the video and the notes",data:JAVA},
  {id:"springboot",about:"How a request flows, REST APIs, data access, and the errors you will actually hit.",name:"Spring Boot",title:"Spring Boot, from the first request to security",desc:"40 lectures and a project from the Coder Army playlist, articles from the video and the notes · new lectures are added in batches",data:SPRINGBOOT},
  {id:"lld",about:"SOLID and design patterns: the code without a pattern, then with it.",name:"LLD",desc:"Coder Army playlist, topics get added soon"},
  {id:"hld",about:"Requirements, architecture and trade-offs behind large systems.",name:"HLD",desc:"Topics get added after LLD"},
  {id:"genai",about:"How an LLM works, prompts, embeddings, RAG and agents, from a backend developer's side.",name:"GenAI",desc:"Topics get added after HLD"}
];
