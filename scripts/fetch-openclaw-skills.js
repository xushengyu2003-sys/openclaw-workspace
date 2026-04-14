const https = require('https');

// GitHub API to fetch popular OpenClaw skills
async function fetchOpenClawSkills() {
  const query = encodeURIComponent('openclaw+skill');
  const url = `https://api.github.com/search/repositories?q=${query}&sort=stars&order=desc&per_page=20`;

  return new Promise((resolve, reject) => {
    https.get(url, {
      headers: {
        'User-Agent': 'OpenClaw-Skill-Collector/1.0'
      }
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          const repos = JSON.parse(data);
          resolve(repos.items.map(repo => ({
            name: repo.name,
            full_name: repo.full_name,
            stars: repo.stargazers_count,
            description: repo.description,
            url: repo.html_url,
            language: repo.language,
            updated: repo.updated_at
          })));
        } catch (e) {
          reject(e);
        }
      });
    }).on('error', reject);
  });
}

// Fetch Chinese community curated skills
async function fetchChineseCuratedSkills() {
  const query = encodeURIComponent('openclaw+skill+stars:>100');
  const url = `https://api.github.com/search/repositories?q=${query}&sort=stars&order=desc&per_page=15`;

  return new Promise((resolve, reject) => {
    https.get(url, {
      headers: {
        'User-Agent': 'OpenClaw-Skill-Collector/1.0'
      }
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          const repos = JSON.parse(data);
          resolve(repos.items.map(repo => ({
            name: repo.name,
            full_name: repo.full_name,
            stars: repo.stargazers_count,
            description: repo.description,
            url: repo.html_url,
            language: repo.language,
            updated: repo.updated_at
          })));
        } catch (e) {
          reject(e);
        }
      });
    }).on('error', reject);
  });
}

// Main execution
(async () => {
  console.log('🔍 Fetching top OpenClaw skills...\n');

  const [globalSkills, chineseSkills] = await Promise.all([
    fetchOpenClawSkills(),
    fetchChineseCuratedSkills()
  ]);

  const allSkills = [...globalSkills, ...chineseSkills];

  console.log('📊 Top OpenClaw Skills (Global + Chinese):\n');
  allSkills.slice(0, 20).forEach((skill, index) => {
    console.log(`${index + 1}. ${skill.name} - ⭐ ${skill.stars} ${skill.language ? `(${skill.language})` : ''}`);
    console.log(`   ${skill.description || 'No description'}`);
    console.log(`   ${skill.url}\n`);
  });

  console.log('✅ Total skills found:', allSkills.length);
})();
