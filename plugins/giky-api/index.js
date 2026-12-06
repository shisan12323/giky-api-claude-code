import { readdir } from "node:fs/promises";

export const description = "Plan and review Giky API image and video workflows using 20 reusable skills.";

export default async function registerVisualWorkflows(amp) {
    const entries = await readdir(new URL("./skills/", import.meta.url), { withFileTypes: true });
    const skillDirectories = entries
        .filter((entry) => entry.isDirectory())
        .map((entry) => entry.name)
        .sort();

    for (const name of skillDirectories) {
        await amp.registerSkill({ path: `skills/${name}` });
    }
    amp.logger.log(`Giky visual workflows registered ${skillDirectories.length} skills`);
}
