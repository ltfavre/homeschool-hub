// Creates a local test database with one parent and two students.
// Local only: these accounts never exist on the live site.
//   npm run dev:seed   then   npm run dev   and sign in at http://localhost:3000
//   Parent:   dev-parent / dev-only-password
//   Students: dev-grade4, dev-grade7 (same password)
import { webcrypto as crypto } from 'node:crypto';
import { writeFileSync } from 'node:fs';
import { execSync } from 'node:child_process';

const PASSWORD = 'dev-only-password';
const hash = async (password, salt) => {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(password), 'PBKDF2', false, ['deriveBits']);
  const bits = await crypto.subtle.deriveBits({ name: 'PBKDF2', salt: new TextEncoder().encode(salt), iterations: 100000, hash: 'SHA-256' }, key, 256);
  return Array.from(new Uint8Array(bits), b => b.toString(16).padStart(2, '0')).join('');
};
const users = [
  ['parent-1', 'dev-parent', 'Test Parent', 'parent', null],
  ['student-4', 'dev-grade4', 'Test Student · Grade 4', 'student', '4'],
  ['student-7', 'dev-grade7', 'Test Student · Grade 7', 'student', '7'],
];
let sql = '';
for (const [id, username, name, role, grade] of users) {
  const salt = 'dev-salt-' + id;
  sql += `INSERT OR REPLACE INTO family_users (id,username,display_name,role,grade,password_hash,password_salt,active) VALUES ('${id}','${username}','${name}','${role}',${grade ? `'${grade}'` : 'NULL'},'${await hash(PASSWORD, salt)}','${salt}',1);\n`;
}
writeFileSync('.wrangler/dev-seed.sql', sql);
const run = file => execSync(`npx wrangler d1 execute homeschool-hub-db --local --file ${file}`, { stdio: 'inherit'});
run('schema.sql');
run('.wrangler/dev-seed.sql');
console.log('Seeded. Sign in as dev-parent / ' + PASSWORD);
