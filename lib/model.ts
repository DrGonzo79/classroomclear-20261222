import fixtures from "../data/demo.json";
export type Tool=(typeof fixtures.tools)[number];
export const tools=fixtures.tools; export const initialRequests=fixtures.requests; export const mandates=fixtures.mandates;
export function triageRequest(input:{hasDpa:boolean;studentAccounts:boolean;trainsOnData:boolean}){let risk=10;const actions:string[]=[];if(input.studentAccounts){risk+=25;actions.push("Confirm age, consent, and account controls");}if(!input.hasDpa){risk+=35;actions.push("Obtain and review a district DPA");}if(input.trainsOnData){risk+=30;actions.push("Disable training on district data");}if(!actions.length)actions.push("Record the approval owner and renewal date");return{risk:Math.min(risk,100),status:risk>=70?"Hold":risk>=40?"Needs review":"Ready",actions};}
