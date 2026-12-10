/**
 * Reconciles XML-tagged prompt sections against Pi's `forceSystemPrompt` override.
 *
 * When an earlier `before_agent_start` handler returns `{ systemPrompt }`, Pi writes
 * `options.forceSystemPrompt` and projects that string as the only system prompt sent
 * to the model, discarding later `options.sections` edits. Mirroring section updates
 * into `forceSystemPrompt` keeps structured sections intact on normal runs while still
 * delivering required sections when an earlier extension forced the prompt text.
 */

export function stripForcedSections(prompt: string, names: readonly string[]): string {
	let result = prompt;
	for (const name of names) {
		const escaped = name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
		const startedWith = new RegExp(`^<${escaped}>\\r?\\n`).test(result);
		const block = new RegExp(
			`(?:^|\\r?\\n(?:\\r?\\n)?)<${escaped}>\\r?\\n(?:[\\s\\S]*?\\r?\\n)?</${escaped}>(?=$|\\r?\\n)`,
			"g",
		);
		result = result.replace(block, "");
		if (startedWith) result = result.replace(/^(?:\r?\n)+/, "");
	}
	return result;
}

export function applyForcedSection(
	options: { forceSystemPrompt?: string },
	sectionName: string,
	content: string | undefined,
	managedSections: readonly string[],
	alreadyPresent?: (strippedForced: string) => boolean,
): { systemPrompt: string } | undefined {
	if (typeof options.forceSystemPrompt !== "string") return undefined;
	const stripped = stripForcedSections(options.forceSystemPrompt, managedSections);
	let next = stripped;
	if (content && !alreadyPresent?.(stripped)) {
		const block = `<${sectionName}>\n${content}\n</${sectionName}>`;
		next = stripped.length > 0 ? `${stripped}\n\n${block}` : block;
	}
	if (next === options.forceSystemPrompt) return undefined;
	options.forceSystemPrompt = next;
	return { systemPrompt: next };
}
