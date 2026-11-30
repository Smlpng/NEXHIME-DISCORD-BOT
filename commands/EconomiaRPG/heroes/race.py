from typing import Optional

import discord
from discord.ext import commands

from commands.EconomiaRPG.utils.command_adapter import CommandContextAdapter
from commands.EconomiaRPG.utils.database import (
    HUMAN_ORIGINS,
    ensure_profile,
    get_active_hero,
    set_active_hero_race,
)


class RaceSelect(discord.ui.Select):
    def __init__(self):
        options = [discord.SelectOption(label=origin, value=origin) for origin in HUMAN_ORIGINS]
        super().__init__(placeholder="Selecione sua origem humana", min_values=1, max_values=1, options=options)

    async def callback(self, interaction: discord.Interaction):
        self.view.selected_value = self.values[0]
        await interaction.response.defer()
        self.view.stop()


class RaceView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=60)
        self.selected_value: Optional[str] = None
        self.add_item(RaceSelect())


class Race(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="escolher_raca", aliases=["escolher_origem"])
    async def escolher_raca(self, ctx, *, origem: Optional[str] = None):
        """Define a origem humana do herói atual."""
        inte = CommandContextAdapter(ctx)
        ensure_profile(inte.user.id)
        hero = get_active_hero(inte.user.id)

        if hero is None:
            return await inte.response.send_message("Seu perfil ainda não está pronto para escolher uma raça.")

        if hero.get("race") and hero["race"] != "Humano":
            return await inte.response.send_message(f"Seu herói já tem uma origem definida: {hero['race']}.", ephemeral=True)

        if origem is None:
            view = RaceView()
            await inte.response.send_message("Escolha a origem humana do seu herói:", view=view, ephemeral=True)
            await view.wait()
            if view.selected_value is None:
                return await inte.followup.send("Tempo esgotado. Tente novamente quando quiser.", ephemeral=True)
            origem = view.selected_value

        if origem is None:
            options = ", ".join(HUMAN_ORIGINS)
            return await inte.response.send_message(f"Informe uma origem humana válida. Opções: {options}")

        selected_origin = next((item for item in HUMAN_ORIGINS if item.casefold() == origem.casefold()), None)
        if selected_origin is None:
            return await inte.response.send_message("Origem inválida. Use uma das opções mostradas pelo comando.", ephemeral=True)

        set_active_hero_race(inte.user.id, selected_origin)

        embed = discord.Embed(title="Origem definida", color=discord.Color.blue())
        embed.add_field(name="Herói", value=inte.user.display_name, inline=True)
        embed.add_field(name="Origem", value=selected_origin, inline=True)
        embed.set_footer(text="Você pode ver essa informação no menu do herói.")
        await inte.response.send_message(embed=embed, ephemeral=True)


async def setup(bot):
    await bot.add_cog(Race(bot))