const tg = window.Telegram && window.Telegram.WebApp ? window.Telegram.WebApp : null;

if (tg) {
  tg.ready();
  tg.expand();
}

const userCard = document.getElementById("userCard");
const roleBadge = document.getElementById("roleBadge");
const storiesList = document.getElementById("storiesList");
const closeBtn = document.getElementById("closeBtn");

async function initAuth() {
  if (!tg || !tg.initData) {
    userCard.textContent = "Opened outside Telegram WebApp context (preview mode).";
    return;
  }

  const tgUser = tg.initDataUnsafe && tg.initDataUnsafe.user ? tg.initDataUnsafe.user : null;
  if (tgUser) {
    userCard.textContent = `Signed in as ${tgUser.first_name || ""} ${tgUser.last_name || ""} (ID: ${tgUser.id})`.trim();
  }

  try {
    const res = await fetch("/api/auth", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ initData: tg.initData }),
    });
    const data = await res.json();
    if (data.ok) {
      roleBadge.textContent = data.is_owner ? "Owner / Admin" : "Member";
    } else {
      roleBadge.textContent = "Unverified";
    }
  } catch (err) {
    roleBadge.textContent = "Auth Error";
  }
}

async function loadStories() {
  const res = await fetch("/api/stories");
  const data = await res.json();
  storiesList.innerHTML = "";

  for (const story of data.stories || []) {
    const card = document.createElement("div");
    card.className = "story-card";
    card.innerHTML = `
      <div class="story-top">
        <div class="story-title">${story.title}</div>
        <span class="story-badge">${story.badge}</span>
      </div>
      <div class="story-meta">${story.category} • ${story.episodes}</div>
      <div class="story-desc">${story.description.trim()}</div>
      <button class="btn-primary">Request Story via Bot</button>
    `;

    card.querySelector("button").addEventListener("click", () => {
      const msg = `Requesting story: ${story.title} (${story.episodes})`;
      if (tg && typeof tg.sendData === "function") {
        tg.sendData(JSON.stringify({ action: "request_story", story_id: story.id, title: story.title }));
      } else if (tg) {
        tg.showAlert(msg);
      } else {
        alert(msg);
      }
    });

    storiesList.appendChild(card);
  }
}

closeBtn.addEventListener("click", () => {
  if (tg) {
    tg.close();
  } else {
    window.close();
  }
});

initAuth();
loadStories();
