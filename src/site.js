const filters = document.querySelector('.filters');
const buttons = [...filters.querySelectorAll('button')];
const papers = [...document.querySelectorAll('.paper')];
function selectTopic(topic) {
  for (const paper of papers) {
    paper.hidden = topic !== 'all' && !paper.dataset.topics.split(' ').includes(topic);
  }
  for (const button of buttons) {
    button.setAttribute('aria-pressed', String(button.dataset.filter === topic));
  }
}
for (const button of buttons) {
  button.addEventListener('click', () => selectTopic(button.dataset.filter));
}
selectTopic('all');
filters.hidden = false;
