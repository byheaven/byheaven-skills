/**
 * Pi adapter for the manager plugin: loads the session's role.
 *
 * Pi has no native role setting, so at the start of every run this extension
 * reads a role skill, strips its frontmatter and sets the body as one
 * system-prompt section. The role is `task-owner` unless the working
 * directory's `.claude/settings.json` names another of this plugin's session
 * roles in its `agent` field: the same project setting that selects the role
 * in Claude Code, so one declaration serves both hosts. It adds no reminder
 * and no completion check.
 */

import { readFile } from "node:fs/promises";
import { join } from "node:path";
import type { BuildSystemPromptOptions, ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { applyForcedSection } from "./forced-prompt.ts";

const DEFAULT_ROLE = "task-owner";
/** Session roles this plugin ships, each with the prompt section it fills. */
const SECTIONS: Record<string, string> = { "task-owner": "task_owner_role", manager: "manager_role" };
const MANAGED_SECTIONS = Object.values(SECTIONS);

/** The role the project at `cwd` names, else the default; an unreadable setting falls back to the default. */
export async function projectRole(cwd: string | undefined): Promise<string> {
	if (!cwd) return DEFAULT_ROLE;
	try {
		const agent = JSON.parse(await readFile(join(cwd, ".claude", "settings.json"), "utf8"))?.agent;
		return typeof agent === "string" && Object.hasOwn(SECTIONS, agent) ? agent : DEFAULT_ROLE;
	} catch {
		return DEFAULT_ROLE;
	}
}

export default function sessionRole(pi: ExtensionAPI) {
	let forcedRunOptions: BuildSystemPromptOptions | undefined;
	let sectionsAtRoleInjection = new Map<string, string>();

	pi.on("before_agent_start", async (event) => {
		const options = event.systemPromptOptions;
		const role = await projectRole(options.cwd);
		const raw = await readFile(new URL(`../skills/${role}/SKILL.md`, import.meta.url), "utf8");
		const body = raw.replace(/^---\n[\s\S]*?\n---\n/, "").trim();
		const section = SECTIONS[role];
		for (const name of MANAGED_SECTIONS) delete options.sections[name];
		options.sections[section] = body;
		const result = applyForcedSection(options, section, body, MANAGED_SECTIONS, (stripped) =>
			stripped.includes(body),
		);
		if (typeof options.forceSystemPrompt === "string") {
			forcedRunOptions = options;
			sectionsAtRoleInjection = new Map(Object.entries(options.sections));
		} else {
			forcedRunOptions = undefined;
			sectionsAtRoleInjection = new Map();
		}
		return result;
	});

	// Built-in extensions (such as codemode and mcp_servers) write options.sections after package
	// extensions run in before_agent_start; mirror those late sections before Pi projects forceSystemPrompt.
	pi.on("context", () => {
		if (!forcedRunOptions || typeof forcedRunOptions.forceSystemPrompt !== "string") return;
		for (const [name, content] of Object.entries(forcedRunOptions.sections ?? {})) {
			if (!content || sectionsAtRoleInjection.get(name) === content) continue;
			applyForcedSection(forcedRunOptions, name, content, [name], (stripped) => stripped.includes(content));
		}
	});

	pi.on("agent_end", () => {
		forcedRunOptions = undefined;
		sectionsAtRoleInjection = new Map();
	});
}
