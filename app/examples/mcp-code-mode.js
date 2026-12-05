// Async body for cy_tools_execute. Input: {query: "cpp"}.
// Metadata is discovered explicitly; no host filesystem, Node.js or shell API is used.
const categories = tools.search({view: 'categories'});
const schema = tools.describe('workspace.files');
const page = await tools.call('workspace.files', {limit: 100}, {
  grep: {text: input.query, ignore_case: true, limit: 10, context_lines: 1}
});
const status = await tools.call('service.status', {});
return {
  state: status.service.state,
  categories: categories.total_categories,
  matches: page.matches,
  complete: page.complete,
  resource: page.resource,
  nextCursor: page.nextCursor ?? null
};
