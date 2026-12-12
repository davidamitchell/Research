// The one keyword scorer for every search surface (W-0083, W-0084).
// search-runtime.js imports it; build_site.py inlines this file into BROWSE_JS
// with its exports stripped, so keep it plain functions and `var`.

var SEARCH_ALIASES = {
  ai: ['artificial intelligence'],
  ml: ['machine learning'],
  llm: ['large language model', 'large language models'],
  nlp: ['natural language processing'],
  rag: ['retrieval augmented generation'],
  iam: ['identity and access management'],
  apm: ['application performance monitoring'],
  itsm: ['it service management'],
  ux: ['user experience'],
  ui: ['user interface'],
};

export function normalizeSearchText(value) {
  return String(value || '')
    .normalize('NFKD')
    .replace(/\p{M}+/gu, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, ' ')
    .trim();
}

export function expandTokenForms(token) {
  var forms = {};
  var t = normalizeSearchText(token);
  if (!t) return [];
  forms[t] = true;

  // Every stem keeps at least 3 characters, so "is" never becomes "i".
  if (t.endsWith('ies') && t.length > 4) forms[t.slice(0, -3) + 'y'] = true;
  if (t.endsWith('es') && t.length > 4) forms[t.slice(0, -2)] = true;
  if (t.endsWith('s') && t.length > 3) forms[t.slice(0, -1)] = true;
  if (t.endsWith('ing') && t.length > 5) forms[t.slice(0, -3)] = true;
  if (t.endsWith('ed') && t.length > 4) forms[t.slice(0, -2)] = true;

  (SEARCH_ALIASES[t] || []).forEach(function (a) {
    forms[normalizeSearchText(a)] = true;
  });
  return Object.keys(forms);
}

export function scoreSearchMatch(query, haystack) {
  var q = normalizeSearchText(query);
  var text = normalizeSearchText(haystack);
  if (!q || !text) return 0;

  var textTokens = text.split(' ').filter(Boolean);
  var textTokenSet = {};
  textTokens.forEach(function (t) {
    textTokenSet[t] = true;
  });

  var score = text.indexOf(q) !== -1 ? 80 : 0;
  var queryTokens = q.split(' ').filter(Boolean);
  if (!queryTokens.length) return score;

  var matched = 0;
  queryTokens.forEach(function (token) {
    var forms = expandTokenForms(token);
    var tokenMatched = false;
    var best = 0;

    for (var i = 0; i < forms.length; i += 1) {
      var form = forms[i];
      if (!form) continue;
      if (textTokenSet[form]) {
        tokenMatched = true;
        best = Math.max(best, 18);
        break;
      }
      if (text.indexOf(form) !== -1) {
        tokenMatched = true;
        best = Math.max(best, 14);
      } else if (form.indexOf(' ') === -1) {
        // Prefix match in either direction; a multi-word alias matches only as
        // a phrase, and a text token shorter than 3 characters never counts as
        // a prefix of the query (otherwise "a" would match "ai").
        for (var j = 0; j < textTokens.length; j += 1) {
          var tokenInText = textTokens[j];
          if (
            tokenInText.indexOf(form) === 0 ||
            (tokenInText.length >= 3 && form.indexOf(tokenInText) === 0)
          ) {
            tokenMatched = true;
            best = Math.max(best, 10);
            break;
          }
        }
      }
      if (best >= 18) break;
    }

    if (tokenMatched) {
      matched += 1;
      score += best;
    }
  });

  if (matched === 0) return 0;
  if (matched < queryTokens.length && score < 80) return 0;
  return score;
}
