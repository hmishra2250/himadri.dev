import type { Metadata } from "next";
import { siteConfig } from "@/lib/metadata";
import { publicRoutes, routeManifest } from "@/lib/routes";

export type RouteSeo = {
  path: string;
  title: string;
  description: string;
  canonicalPath: string;
  openGraphTitle: string;
  openGraphDescription: string;
  lastModified: string;
};

const routeSeoData = {
  "/": {
    title:
      "Himadri Mishra | AI Engineer | Agents, Evaluation and Developer Tools",
    description:
      "I lead product engineering across the AI portfolio at Mudita Studios. Previously, I led Agent Experience research and engineering at Firecrawl.",
    canonicalPath: "/",
    openGraphTitle: "Himadri Mishra | AI Engineer",
    openGraphDescription:
      "I build agents. Then I try to break them. Explore the AI products I lead at Mudita Studios and my Agent Experience work.",
    lastModified: "2026-12-20",
  },
  "/work/mudita": {
    title: "Product engineering at Mudita Studios",
    description:
      "How Himadri Mishra leads delivery across AI products at Mudita Studios: workflow automation, requirements, business diagnostics and coding-agent review.",
    canonicalPath: "/work/mudita",
    openGraphTitle:
      "From customer workflows to working products | Himadri Mishra",
    openGraphDescription:
      "Product scope, architecture and delivery across the Mudita Studios portfolio, with a visual walkthrough of coding-agent and browser QA review.",
    lastModified: "2026-12-20",
  },
  "/resume": {
    title: "Resume",
    description:
      "Download the one-page resume or full CV for Himadri Mishra. Work includes agent evaluation, developer tools and production machine learning.",
    canonicalPath: "/resume",
    openGraphTitle: "Resume | Himadri Mishra",
    openGraphDescription:
      "AI engineering at Mudita Studios, Firecrawl and Knit, with earlier work in search and computer vision.",
    lastModified: "2026-12-20",
  },
} satisfies Record<string, Omit<RouteSeo, "path">>;

export const routeSeoEntries: RouteSeo[] = Object.entries(routeSeoData).map(
  ([path, seo]) => ({ path, ...seo }),
);

const routeSeoByPath = new Map(
  routeSeoEntries.map((entry) => [entry.path, entry] as const),
);

export function getRouteSeo(path: string): RouteSeo {
  const seo = routeSeoByPath.get(path);
  if (!seo) throw new Error(`Missing SEO registry entry for route: ${path}`);
  return seo;
}

export function buildCanonicalUrl(path: string): string {
  if (!path.startsWith("/")) {
    throw new Error(`Canonical path must start with /: ${path}`);
  }
  return new URL(path, siteConfig.url).toString();
}

export function buildOpenGraphMetadata(path: string): Metadata["openGraph"] {
  const seo = getRouteSeo(path);
  return {
    title: seo.openGraphTitle,
    description: seo.openGraphDescription,
    url: buildCanonicalUrl(seo.canonicalPath),
    siteName: siteConfig.name,
    type: "website",
    images: [
      {
        url: siteConfig.ogImage,
        width: 1200,
        height: 630,
        alt: siteConfig.ogImageAlt,
      },
    ],
  };
}

export function buildPageMetadata(path: string): Metadata {
  const seo = getRouteSeo(path);
  return {
    title: path === "/" ? { absolute: seo.title } : seo.title,
    description: seo.description,
    alternates: {
      canonical: buildCanonicalUrl(seo.canonicalPath),
    },
    openGraph: buildOpenGraphMetadata(path),
    twitter: {
      card: "summary_large_image",
      title: seo.openGraphTitle,
      description: seo.openGraphDescription,
      images: [
        {
          url: siteConfig.ogImage,
          alt: siteConfig.ogImageAlt,
        },
      ],
    },
  };
}

export function assertSeoRegistryMatchesPublicRoutes(): string[] {
  const errors: string[] = [];
  const publicPaths = new Set(publicRoutes.map((route) => route.path));
  const manifestPaths = new Set(routeManifest.map((route) => route.path));

  for (const route of publicRoutes) {
    if (!routeSeoByPath.has(route.path)) {
      errors.push(`public route missing SEO registry entry: ${route.path}`);
    }
  }

  for (const entry of routeSeoEntries) {
    if (!manifestPaths.has(entry.path)) {
      errors.push(`SEO registry contains unknown route: ${entry.path}`);
    }
    if (!publicPaths.has(entry.path)) {
      errors.push(`SEO registry contains non-public route: ${entry.path}`);
    }
    if (entry.canonicalPath !== entry.path) {
      errors.push(`SEO canonical path must match route path: ${entry.path}`);
    }
  }

  return errors;
}
