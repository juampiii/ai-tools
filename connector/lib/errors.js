'use strict';
// "Not configured or not supported": the caller may fall back to its own tools.
class NotConfigured extends Error {}
module.exports = { NotConfigured };
