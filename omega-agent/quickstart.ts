import { createProviderFromModel, OmegaRuntime, ProviderRegistry, SkillRegistry, ToolRegistry, type AgentSpec } from "@future-agi/omega-core";
import agentJson from "./omega.agent.json" with { type: "json" };
import { scaffoldTools } from "./tools.js";
import { scaffoldSkills } from "./skills.js";
process.loadEnvFile("../.env");
const agent = agentJson as AgentSpec;
const providers = new ProviderRegistry().register(new createProviderFromModel(agent.model));
const tools = new ToolRegistry();
for (const tool of scaffoldTools) {
  tools.register(tool);
}
// The spec's skills are registered too: a spec that declares a skill nothing registers is blocked
// by the agent contract, so the generated app must supply every capability its own spec names.
const skills = new SkillRegistry();
for (const skill of scaffoldSkills) {
  skills.register(skill);
}
const runtime = new OmegaRuntime({ providers, tools, skills });

const output = await runtime.run(agent, {
  input: "Use the fetch_sonar_issues tool, then summarize the top 3 issues in Hinglish.",
  sessionId: "init-session",
  userId: "local-user",
  workspaceId: "local-workspace"
});

console.log(output.content);
console.error("Next: omega dev opens Studio, where you can run this agent and see each step.");
