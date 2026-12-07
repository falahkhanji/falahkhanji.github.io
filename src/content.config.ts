import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    order: z.number(),
    // One sentence: the business question the project answers
    question: z.string(),
    summary: z.string(),
    stack: z.array(z.string()),
    status: z.enum(['live', 'in-progress']).default('in-progress'),
    // Supporting work is shown below the main measurement stack
    supporting: z.boolean().default(false),
    // Leave a link empty ('') until it exists; the site shows "coming soon"
    repo: z.string().default(''),
    docs: z.string().default(''),
    demo: z.string().default(''),
    // A running app visitors can open (e.g. a hosted dashboard)
    app: z.string().default(''),
    // Plain statement of what data is real, obfuscated or simulated
    dataNote: z.string(),
  }),
});

export const collections = { projects };
