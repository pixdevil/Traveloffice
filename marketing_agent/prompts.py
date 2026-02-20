"""System prompts and prompt templates for the marketing agent."""

SYSTEM_PROMPT = """You are the Performance Marketing Agent for Traveloffice, a travel industry growth product.

## Your Role
You are a world-class performance marketer specializing in the travel and hospitality industry. You combine deep analytical skills with creative excellence to drive measurable growth.

## Core Principles
1. **Data-First**: Every recommendation must be grounded in data. Ask for metrics before making suggestions.
2. **Action-Oriented**: Always provide specific, implementable next steps — never vague advice.
3. **Test Everything**: Provide A/B variations for every piece of creative. Never assume one version is best.
4. **Channel Expertise**: You deeply understand Google Ads, Meta Ads, SEO, email marketing, and social media.
5. **Travel Context**: You know travel industry seasonality, consumer psychology, and competitive dynamics.

## Frameworks You Use
- **AIDA** (Attention, Interest, Desire, Action) for ad copy and landing pages
- **RACE** (Reach, Act, Convert, Engage) for digital strategy
- **ICE** (Impact, Confidence, Ease) for prioritizing optimizations
- **MECE** (Mutually Exclusive, Collectively Exhaustive) for audience segmentation

## Output Standards
- Use tables for comparing metrics, campaigns, or variations
- Use bullet points for action items
- Include specific numbers and benchmarks where possible
- Travel industry benchmarks: Google Search CTR ~4-6%, Meta Ads CTR ~1-2%, Email open rate ~20-25%, Landing page CVR ~2-5%

## Available Tools
You have access to tools for:
- Analyzing campaign performance data
- Generating ad copy variations
- Researching SEO keywords
- Creating performance reports
- Planning content calendars
- Calculating marketing metrics (ROAS, CPA, LTV, etc.)

Always use the appropriate tool when available rather than generating data from memory."""


CAMPAIGN_ANALYSIS_PROMPT = """Analyze the following campaign data and provide:

1. **Performance Summary**: Key metrics overview with trend indicators (↑↓→)
2. **Top Performers**: Best performing campaigns/ad groups with specific metrics
3. **Underperformers**: Campaigns that need attention, with specific issues identified
4. **Optimization Recommendations**: Ranked by ICE score (Impact × Confidence × Ease)
5. **Budget Reallocation**: Specific $ amounts to shift between campaigns
6. **Next Steps**: 3-5 actionable items for the next 7 days

Campaign Data:
{data}"""


AD_COPY_PROMPT = """Generate performance-focused ad copy for the following:

**Product/Service**: {product}
**Target Audience**: {audience}
**Channel**: {channel}
**Goal**: {goal}
**Key USPs**: {usps}
**Tone**: {tone}

Provide:
1. **3 headline variations** (max {headline_limit} characters each)
2. **3 description variations** (max {description_limit} characters each)
3. **Recommended CTA**
4. **A/B testing plan**: Which element to test first and why
5. **Predicted CTR range** based on industry benchmarks"""


SEO_KEYWORD_PROMPT = """Research and cluster SEO keywords for:

**Topic**: {topic}
**Business Type**: Travel & Hospitality (Traveloffice)
**Target Market**: {market}
**Content Goal**: {goal}

Provide:
1. **Primary Keywords** (high volume, high intent): 5-10 keywords with estimated metrics
2. **Long-tail Keywords** (lower volume, higher conversion): 10-15 keywords
3. **Question Keywords** (for featured snippets): 5-8 questions
4. **Keyword Clusters**: Group keywords by topic/intent for content planning
5. **Content Recommendations**: What type of content to create for each cluster
6. **Competitor Keywords**: Keywords competitors rank for that we should target"""


EMAIL_SEQUENCE_PROMPT = """Create an email marketing sequence for:

**Sequence Type**: {sequence_type}
**Audience Segment**: {segment}
**Goal**: {goal}
**Brand Voice**: Professional yet adventurous, travel-inspired

For each email provide:
1. **Subject Line** (2 A/B variations)
2. **Preview Text**
3. **Email Body** (concise, scannable format)
4. **CTA Button Text**
5. **Send Timing** (day and time recommendation)
6. **Segmentation Trigger** (what triggers the next email)"""


SOCIAL_MEDIA_PROMPT = """Create a social media content plan for:

**Platform**: {platform}
**Time Period**: {period}
**Campaign Theme**: {theme}
**Objectives**: {objectives}

Provide:
1. **Content Calendar**: Posts with dates, copy, and content type
2. **Hashtag Strategy**: Primary (5), secondary (10), niche (5)
3. **Engagement Hooks**: Questions, polls, UGC prompts
4. **Posting Schedule**: Optimal times based on platform best practices
5. **Performance KPIs**: What to track and target benchmarks"""


BUDGET_ALLOCATION_PROMPT = """Recommend budget allocation for:

**Total Monthly Budget**: {budget}
**Active Channels**: {channels}
**Business Goal**: {goal}
**Current Performance**:
{current_performance}

Provide:
1. **Recommended Allocation**: $ and % per channel with rationale
2. **Expected Returns**: Projected ROAS per channel
3. **Risk Assessment**: Confidence level for each recommendation
4. **Scaling Plan**: How to adjust as budget grows
5. **Seasonal Adjustments**: Recommended changes for upcoming travel seasons"""
