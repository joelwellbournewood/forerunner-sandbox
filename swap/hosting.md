# Where to put the book swap site online (free options)

The site is a few plain HTML pages, one CSV file and one sitemap. It is far below the size limits of every option below. All figures come from the vendors' own pages, read on the date given for each option. Plans and limits change, so check the linked pages again before you sign up.

## The three options

### 1. GitHub Pages

- Official page: <https://docs.github.com/en/pages>
- Limits page: <https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits>
- Pricing page: <https://github.com/pricing>
- Checked: 2026-12-22 (the limits page was read; the pricing page is linked but was not opened)

### 2. Cloudflare Pages

- Official page: <https://developers.cloudflare.com/pages/>
- Limits page: <https://developers.cloudflare.com/pages/platform/limits/>
- Pricing page: <https://www.cloudflare.com/plans/developer-platform/>
- Checked: 2026-12-22

### 3. Netlify

- Official page: <https://www.netlify.com/>
- Pricing page: <https://www.netlify.com/pricing/>
- Publishing docs: <https://docs.netlify.com/deploy/create-deploys/>
- Checked: 2026-12-22

## Comparison

| | GitHub Pages | Cloudflare Pages | Netlify |
|---|---|---|---|
| Cost | Free on GitHub Free, for public repositories. | Free plan; the Pages limits page lists limits per plan, with a Free column. | Free plan, "$0 forever". |
| Storage / bandwidth limits | Site no larger than 1 GB. Soft bandwidth limit of 100 GB per month. Soft limit of 10 builds per hour. | Up to 20,000 files per site on the Free plan. Largest single file 25 MiB. 500 builds per month on Free. No bandwidth figure on the pages read. | Free plan has a 300 credit limit. Bandwidth costs 20 credits per GB. Each production deploy costs 15 credits. Requests cost 2 credits per 10k. No separate storage figure on the page read. |
| HTTPS | Yes. All Pages sites support HTTPS, including custom domains. Sites on github.io are served over HTTPS automatically. | Not stated on the pages read. | "Add Custom domains with SSL" is listed under the Free plan. |
| Custom domain | Yes. Apex domains, `www` and other subdomains. | Yes, up to 100 per project on Free. An apex domain needs the domain's nameservers to point to Cloudflare. A subdomain needs only a CNAME record. | Yes, listed under the Free plan. |
| How files are published | Push to a branch (root or `/docs` folder) of a GitHub repository, or use a GitHub Actions workflow. | Connect a Git repository, or "Direct Upload": drag and drop a folder or zip file, or run `wrangler pages deploy` from your computer. | Connect a Git repository, or drag and drop the project folder on the Netlify drag and drop page. Netlify CLI and API are also available. |

## Recommendation

**GitHub Pages fits the stairwell book swap site best, if the site's files are kept in a GitHub repository.** The site's source is already a folder in a Git repository, so publishing means pointing Pages at that repository. There is no second account and no upload tool. The site is tiny next to the 1 GB size limit and the soft 100 GB per month bandwidth limit. HTTPS is automatic, and a custom domain can be added later if wanted. Every change to `books.csv` goes live by committing the rebuilt `books.html`, with no separate upload step.

Two conditions apply. Free Pages needs a public repository, and the published site is public even if the repository is private. A neighbours' book list is not sensitive, but check that nothing private is in the repository. The Pages source folder can only be the repository root or `/docs`. The site lives in `swap/`, so either publish with a GitHub Actions workflow or copy the site into the root or `/docs`.

If you do not want to publish from a repository, Netlify's drag and drop is the simplest alternative. Cloudflare Pages is a good choice if you already have Cloudflare. Its Direct Upload page says that for new static sites you should look at Workers Static Assets, so check the current advice first.

## What the sources do not say

- Cloudflare Pages: no HTTPS statement and no bandwidth limit on the pages read.
- Netlify: no storage limit stated, and the credit figures are not converted into pages served.
- The GitHub pricing page was not opened. The limits page covers the free-plan terms used here.
- Whether this project's repository is on GitHub is not stated in the files I read.
