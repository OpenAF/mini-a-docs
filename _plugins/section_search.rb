# Build section-level search from rendered headings, so links use exactly the
# same IDs as Kramdown. The existing JSON fields remain available to consumers.
require 'json'
require 'cgi'

Jekyll::Hooks.register :site, :post_render do |site|
  index = site.pages.find { |p| p.url == '/search-data.json' }
  next unless index
  entries = JSON.parse(index.output)
  text = lambda do |value|
    CGI.unescapeHTML(value.gsub(/<script\b[^>]*>.*?<\/script>/mi, '')
      .gsub(/<style\b[^>]*>.*?<\/style>/mi, '').gsub(/<[^>]+>/, ' ')
      .gsub(/\s+/, ' ').strip)
  end
  site.pages.each do |page|
    next unless page.data['title']
    body = page.output.to_s.split('<div class="post-content">', 2)[1]
    next unless body
    body = body.split('</article>', 2)[0]
    canonical = "#{site.baseurl}#{page.url}".gsub(%r{/{2,}}, '/')
    entry = entries.find { |doc| doc['url'] == canonical }
    entry['content'] = text.call(body) if entry
    matches = body.to_enum(:scan, /<h([2-4])\b[^>]*\bid="([^"]+)"[^>]*>(.*?)<\/h\1>/mi).map { Regexp.last_match }
    toc = matches.select { |match| match[1] == '2' }.map do |match|
      "<li><a href=\"##{CGI.escapeHTML(match[2])}\">#{CGI.escapeHTML(text.call(match[3]))}</a></li>"
    end
    page.output = page.output.sub('<div id="page-toc-links"></div>', '<div id="page-toc-links"><ul>' + toc.join + '</ul></div>')
    next if page.data['search_exclude'] || page.url == '/search/'
    matches.each_with_index do |match, i|
      finish = i + 1 < matches.length ? matches[i + 1].begin(0) : body.length
      content = text.call(body[match.end(0)...finish])
      next if content.empty?
      entries << {
        'title' => "#{page.data['title']} › #{text.call(match[3])}",
        'url' => "#{site.baseurl}#{page.url}##{match[2]}".gsub(%r{/{2,}}, '/'),
        'content' => content,
        'type' => page.url == '/whats-new/' ? 'history' : 'section',
        'category' => page.data['section'] || 'Guides'
      }
    end
  end
  index.output = JSON.generate(entries)
end
