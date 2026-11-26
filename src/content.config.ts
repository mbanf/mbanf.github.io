import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string().optional(),
    start: z.number(),
    end: z.number().nullable().default(null),
    era: z.string(),
    topics: z.array(z.string()),
    // published: peer-reviewed or released · ongoing: active work · legacy: early work
    // preprint: public preprint · in-preparation: manuscript not yet public
    status: z.enum(['published', 'ongoing', 'legacy', 'preprint', 'in-preparation']).default('published'),
    featured: z.boolean().default(true),
    order: z.number().default(100),
    hero: z.object({
      src: z.string(),
      alt: z.string(),
      caption: z.string().optional(),
      fit: z.enum(['cover', 'contain']).default('contain'),
      position: z.string().optional(),
    }).optional(),
    thumb: z.string().optional(), // card image, when the hero crops badly at 16:9
    summary: z.string(),
    // Headline numbers shown as a stat row under the hero (max 4).
    stats: z.array(z.object({ value: z.string(), label: z.string() })).max(4).default([]),
    // Key findings / takeaways, shown as numbered cards (3–5).
    findings: z.array(z.object({ title: z.string(), text: z.string() })).default([]),
    role: z.string().optional(),
    collaborators: z.array(z.string()).default([]),
    links: z.array(z.object({ label: z.string(), url: z.string() })).default([]),
    figures: z
      .array(z.object({ src: z.string(), alt: z.string(), caption: z.string().optional() }))
      .default([]),
    // Name of an interactive component mounted on the page: forman | factory
    demo: z.string().optional(),
    // Optional full-page interactive (served from /public), linked as a call to action.
    explore: z.object({ label: z.string(), url: z.string(), note: z.string().optional() }).optional(),
    funding: z.array(z.string()).default([]),
  }),
});

export const collections = { projects };
